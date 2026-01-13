"""
PDF Processor Module for Medical Paper Processing

This module handles loading, text extraction, cleaning, and validation
of medical research papers in PDF format.
"""

import os
import PyPDF2
from pathlib import Path
from typing import Dict, List, Optional
import json
from datetime import datetime
import re


class PDFProcessor:
    """
    Handles PDF loading, text extraction, and preprocessing
    for medical research papers.
    """
    
    def __init__(self, 
                 pdf_directory: str = "data/pdfs",
                 output_directory: str = "data/processed"):
        """
        Initialize PDF processor.
        
        Args:
            pdf_directory: Path to folder containing PDFs
            output_directory: Path to save processed text
        """
        self.pdf_directory = Path(pdf_directory)
        self.output_directory = Path(output_directory)
        self.text_output = self.output_directory / "text"
        self.metadata_output = self.output_directory / "metadata"
        
        # Create output directories if they don't exist
        self.text_output.mkdir(parents=True, exist_ok=True)
        self.metadata_output.mkdir(parents=True, exist_ok=True)
        
        # Statistics tracking
        self.stats = {
            "total_processed": 0,
            "successful": 0,
            "failed": 0,
            "errors": []
        }
        
        print(f"PDFProcessor initialized")
        print(f"  PDF Directory: {self.pdf_directory}")
        print(f"  Output Directory: {self.output_directory}")
    
    def load_pdf(self, pdf_path: str) -> PyPDF2.PdfReader:
        """
        Load a PDF file and return PDF reader object.
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            PyPDF2.PdfReader object
            
        Raises:
            FileNotFoundError: If PDF doesn't exist
            Exception: If PDF is corrupted or can't be read
        """
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Validate PDF
                if len(pdf_reader.pages) == 0:
                    raise ValueError(f"PDF has no pages: {pdf_path}")
                
                return pdf_reader
                
        except Exception as e:
            raise Exception(f"Error loading PDF {pdf_path}: {str(e)}")
    
    def extract_text(self, pdf_path: str) -> str:
        """
        Extract text from PDF file.
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            Extracted text as string
        """
        try:
            pdf_path = Path(pdf_path)
            text = ""
            
            # Open and read PDF
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Extract text from each page
                for page_num, page in enumerate(pdf_reader.pages):
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            text += f"\n\n--- Page {page_num + 1} ---\n\n"
                            text += page_text
                    except Exception as e:
                        print(f"  Warning: Error on page {page_num + 1}: {str(e)}")
                        continue
            
            return text
            
        except Exception as e:
            print(f"  Error extracting text: {str(e)}")
            return ""
    
    def clean_text(self, text: str, remove_refs: bool = True) -> str:
        """
        Clean extracted text from PDF.
        
        Args:
            text: Raw extracted text
            remove_refs: Whether to remove references section
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove page number patterns
        text = re.sub(r'\n\d+\n', '\n', text)
        text = re.sub(r'--- Page \d+ ---', '', text)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Fix common PDF extraction issues
        text = text.replace('ﬁ', 'fi')
        text = text.replace('ﬂ', 'fl')
        text = text.replace('�', '')
        
        # Remove references section if requested
        if remove_refs:
            ref_patterns = [
                r'\nReferences\n',
                r'\nREFERENCES\n',
                r'\nBibliography\n',
                r'\nCitations\n'
            ]
            for pattern in ref_patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    text = re.split(pattern, text, flags=re.IGNORECASE)[0]
                    break
        
        # Remove excessive newlines
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def get_metadata(self, pdf_path: str, text: str = "") -> Dict:
        """
        Extract metadata from PDF file.
        
        Args:
            pdf_path: Path to PDF file
            text: Extracted text (optional, for text statistics)
            
        Returns:
            Dictionary containing metadata
        """
        pdf_path = Path(pdf_path)
        metadata = {
            "filename": pdf_path.name,
            "file_path": str(pdf_path),
            "file_size_mb": round(pdf_path.stat().st_size / (1024 * 1024), 2),
            "processed_date": datetime.now().isoformat(),
            "num_pages": 0,
            "num_characters": len(text) if text else 0,
            "num_words": len(text.split()) if text else 0,
            "extraction_method": "PyPDF2",
            "pdf_info": {}
        }
        
        try:
            # Get PDF info
            pdf_reader = self.load_pdf(pdf_path)
            metadata["num_pages"] = len(pdf_reader.pages)
            
            # Get PDF metadata if available
            if pdf_reader.metadata:
                pdf_info = {}
                try:
                    if hasattr(pdf_reader.metadata, 'title') and pdf_reader.metadata.title:
                        pdf_info["title"] = str(pdf_reader.metadata.title)
                    if hasattr(pdf_reader.metadata, 'author') and pdf_reader.metadata.author:
                        pdf_info["author"] = str(pdf_reader.metadata.author)
                    if hasattr(pdf_reader.metadata, 'subject') and pdf_reader.metadata.subject:
                        pdf_info["subject"] = str(pdf_reader.metadata.subject)
                    if hasattr(pdf_reader.metadata, 'creator') and pdf_reader.metadata.creator:
                        pdf_info["creator"] = str(pdf_reader.metadata.creator)
                except Exception as e:
                    pdf_info["metadata_error"] = str(e)
                
                metadata["pdf_info"] = pdf_info
            
        except Exception as e:
            metadata["error"] = str(e)
        
        return metadata
    
    def validate_text(self, text: str, min_length: int = 1000) -> Dict[str, any]:
        """
        Validate extracted text quality.
        
        Args:
            text: Extracted text
            min_length: Minimum acceptable text length
            
        Returns:
            Dictionary with validation results
        """
        validation = {
            "is_valid": True,
            "warnings": [],
            "stats": {}
        }
        
        # Check if text is empty
        if not text or len(text.strip()) == 0:
            validation["is_valid"] = False
            validation["warnings"].append("Text is empty")
            return validation
        
        # Check minimum length
        if len(text) < min_length:
            validation["warnings"].append(f"Text is shorter than {min_length} characters")
        
        # Calculate statistics
        words = text.split()
        validation["stats"] = {
            "num_characters": len(text),
            "num_words": len(words),
            "num_lines": text.count('\n'),
            "avg_word_length": round(sum(len(word) for word in words) / max(len(words), 1), 2)
        }
        
        # Check for gibberish (too many non-alphanumeric characters)
        alphanumeric = sum(c.isalnum() or c.isspace() for c in text)
        ratio = alphanumeric / len(text) if len(text) > 0 else 0
        
        if ratio < 0.6:
            validation["warnings"].append("Text may contain extraction errors (low alphanumeric ratio)")
        
        return validation
    
    def process_single_pdf(self, pdf_path: str) -> Dict:
        """
        Process a single PDF file.
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            Dictionary with processing results
        """
        result = {
            "filename": Path(pdf_path).name,
            "success": False,
            "error": None,
            "metadata": {},
            "validation": {},
            "output_files": {}
        }
        
        try:
            print(f"\n{'='*60}")
            print(f"Processing: {Path(pdf_path).name}")
            print(f"{'='*60}")
            
            # Step 1: Extract text
            print("  [1/5] Extracting text...")
            raw_text = self.extract_text(pdf_path)
            
            if not raw_text:
                raise ValueError("No text extracted from PDF")
            
            print(f"       ✓ Extracted {len(raw_text)} characters")
            
            # Step 2: Clean text
            print("  [2/5] Cleaning text...")
            clean_text = self.clean_text(raw_text)
            print(f"       ✓ Cleaned to {len(clean_text)} characters")
            
            # Step 3: Validate
            print("  [3/5] Validating text...")
            validation = self.validate_text(clean_text)
            result["validation"] = validation
            
            if not validation["is_valid"]:
                raise ValueError(f"Validation failed: {validation['warnings']}")
            
            if validation["warnings"]:
                print(f"       ⚠ Warnings: {', '.join(validation['warnings'])}")
            
            print(f"       ✓ {validation['stats']['num_words']} words, {validation['stats']['num_lines']} lines")
            
            # Step 4: Get metadata
            print("  [4/5] Extracting metadata...")
            metadata = self.get_metadata(pdf_path, clean_text)
            metadata.update(validation["stats"])
            result["metadata"] = metadata
            print(f"       ✓ {metadata['num_pages']} pages, {metadata['file_size_mb']} MB")
            
            # Step 5: Save outputs
            print("  [5/5] Saving outputs...")
            base_name = Path(pdf_path).stem
            
            # Save text
            text_file = self.text_output / f"{base_name}_text.txt"
            with open(text_file, 'w', encoding='utf-8') as f:
                f.write(clean_text)
            result["output_files"]["text"] = str(text_file)
            print(f"       ✓ Text saved: {text_file.name}")
            
            # Save metadata
            metadata_file = self.metadata_output / f"{base_name}_metadata.json"
            with open(metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2)
            result["output_files"]["metadata"] = str(metadata_file)
            print(f"       ✓ Metadata saved: {metadata_file.name}")
            
            result["success"] = True
            print(f"\n✅ SUCCESS! Processed {validation['stats']['num_words']} words")
            
        except Exception as e:
            result["error"] = str(e)
            print(f"\n❌ ERROR: {str(e)}")
            self.stats["errors"].append({
                "filename": Path(pdf_path).name,
                "error": str(e)
            })
        
        return result
    
    def process_all_pdfs(self) -> List[Dict]:
        """
        Process all PDF files in the directory.
        
        Returns:
            List of processing results for each PDF
        """
        # Get all PDF files
        pdf_files = list(self.pdf_directory.glob("*.pdf"))
        
        if not pdf_files:
            print(f"❌ No PDF files found in {self.pdf_directory}")
            return []
        
        print(f"\n{'='*60}")
        print(f"  BATCH PROCESSING: {len(pdf_files)} PDF FILES")
        print(f"{'='*60}\n")
        
        results = []
        
        # Process each PDF
        for idx, pdf_path in enumerate(pdf_files, 1):
            print(f"\n[{idx}/{len(pdf_files)}]", end=" ")
            result = self.process_single_pdf(str(pdf_path))
            results.append(result)
            
            # Update stats
            self.stats["total_processed"] += 1
            if result["success"]:
                self.stats["successful"] += 1
            else:
                self.stats["failed"] += 1
        
        # Print summary
        self._print_summary()
        
        # Save processing report
        self._save_report(results)
        
        return results
    
    def _print_summary(self):
        """Print processing summary."""
        print("\n" + "="*60)
        print("  PROCESSING SUMMARY")
        print("="*60)
        print(f"Total PDFs processed: {self.stats['total_processed']}")
        print(f"✅ Successful: {self.stats['successful']}")
        print(f"❌ Failed: {self.stats['failed']}")
        
        if self.stats["errors"]:
            print("\n⚠️  Errors:")
            for error in self.stats["errors"]:
                print(f"  - {error['filename']}: {error['error']}")
        
        print("="*60)
    
    def _save_report(self, results: List[Dict]):
        """Save processing report to JSON file."""
        report_file = self.output_directory / "processing_report.json"
        report = {
            "timestamp": datetime.now().isoformat(),
            "statistics": self.stats,
            "results": results
        }
        
        try:
            with open(report_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2)
            print(f"\n📄 Report saved to: {report_file}")
        except Exception as e:
            print(f"\n⚠️  Could not save report: {str(e)}")


if __name__ == "__main__":
    # Quick test
    processor = PDFProcessor()
    print("\nPDFProcessor class loaded successfully!")
    print(f"Ready to process PDFs from: {processor.pdf_directory}")
