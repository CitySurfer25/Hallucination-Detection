"""
Text Chunker Module for Medical Paper Processing

This module handles splitting extracted text into manageable chunks
for embedding and retrieval in the RAG pipeline.
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple
from datetime import datetime
import hashlib


class TextChunker:
    """
    Handles splitting text into chunks with overlap for RAG systems.
    """
    
    def __init__(self,
                 chunk_size: int = 1000,
                 overlap: int = 200,
                 input_directory: str = "data/processed/text",
                 output_directory: str = "data/processed/chunks"):
        """
        Initialize text chunker.
        
        Args:
            chunk_size: Target size for each chunk in characters
            overlap: Number of characters to overlap between chunks
            input_directory: Path to folder containing text files
            output_directory: Path to save chunked data
        """
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.input_directory = Path(input_directory)
        self.output_directory = Path(output_directory)
        
        # Create output directory
        self.output_directory.mkdir(parents=True, exist_ok=True)
        
        # Statistics tracking
        self.stats = {
            "total_files_processed": 0,
            "total_chunks_created": 0,
            "successful": 0,
            "failed": 0,
            "errors": []
        }
        
        print(f"TextChunker initialized")
        print(f"  Chunk Size: {chunk_size} characters")
        print(f"  Overlap: {overlap} characters")
        print(f"  Input Directory: {self.input_directory}")
        print(f"  Output Directory: {self.output_directory}")
    
    def split_into_sentences(self, text: str) -> List[str]:
        """
        Split text into sentences for smarter chunking.
        
        Args:
            text: Input text
            
        Returns:
            List of sentences
        """
        # Simple sentence splitter (handles most medical text)
        # Splits on . ! ? followed by space and capital letter
        sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def create_chunks(self, text: str, source_file: str) -> List[Dict]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Input text to chunk
            source_file: Name of source file for metadata
            
        Returns:
            List of chunk dictionaries with metadata
        """
        if not text or len(text) == 0:
            return []
        
        chunks = []
        
        # Split into sentences first for smarter chunking
        sentences = self.split_into_sentences(text)
        
        if not sentences:
            # Fallback to simple character-based splitting
            return self._create_simple_chunks(text, source_file)
        
        current_chunk = ""
        current_position = 0
        chunk_index = 0
        
        for sentence in sentences:
            # Check if adding this sentence would exceed chunk size
            if len(current_chunk) + len(sentence) > self.chunk_size and current_chunk:
                # Save current chunk
                chunk = self._create_chunk_dict(
                    text=current_chunk.strip(),
                    chunk_index=chunk_index,
                    source_file=source_file,
                    start_pos=current_position,
                    end_pos=current_position + len(current_chunk)
                )
                chunks.append(chunk)
                
                # Start new chunk with overlap
                # Take last N characters for overlap
                overlap_text = current_chunk[-self.overlap:] if len(current_chunk) > self.overlap else current_chunk
                current_chunk = overlap_text + " " + sentence
                current_position += len(current_chunk) - len(overlap_text)
                chunk_index += 1
            else:
                # Add sentence to current chunk
                if current_chunk:
                    current_chunk += " " + sentence
                else:
                    current_chunk = sentence
        
        # Don't forget the last chunk
        if current_chunk.strip():
            chunk = self._create_chunk_dict(
                text=current_chunk.strip(),
                chunk_index=chunk_index,
                source_file=source_file,
                start_pos=current_position,
                end_pos=current_position + len(current_chunk)
            )
            chunks.append(chunk)
        
        return chunks
    
    def _create_simple_chunks(self, text: str, source_file: str) -> List[Dict]:
        """
        Fallback: Create chunks by simple character splitting.
        
        Args:
            text: Input text
            source_file: Name of source file
            
        Returns:
            List of chunk dictionaries
        """
        chunks = []
        start = 0
        chunk_index = 0
        text_length = len(text)
        
        while start < text_length:
            # Calculate end position
            end = min(start + self.chunk_size, text_length)
            
            # Extract chunk
            chunk_text = text[start:end].strip()
            
            if chunk_text:
                chunk = self._create_chunk_dict(
                    text=chunk_text,
                    chunk_index=chunk_index,
                    source_file=source_file,
                    start_pos=start,
                    end_pos=end
                )
                chunks.append(chunk)
                chunk_index += 1
            
            # Move start position (with overlap)
            start = end - self.overlap if end < text_length else text_length
        
        return chunks
    
    def _create_chunk_dict(self, text: str, chunk_index: int, source_file: str,
                          start_pos: int, end_pos: int) -> Dict:
        """
        Create a chunk dictionary with metadata.
        
        Args:
            text: Chunk text
            chunk_index: Index of chunk in document
            source_file: Source filename
            start_pos: Start position in original text
            end_pos: End position in original text
            
        Returns:
            Dictionary with chunk data and metadata
        """
        # Generate unique chunk ID
        chunk_id = self._generate_chunk_id(source_file, chunk_index)
        
        # Count words
        word_count = len(text.split())
        
        # Extract source paper name (remove _text.txt suffix)
        paper_name = source_file.replace("_text.txt", "")
        
        return {
            "chunk_id": chunk_id,
            "chunk_index": chunk_index,
            "text": text,
            "char_count": len(text),
            "word_count": word_count,
            "source_file": source_file,
            "paper_name": paper_name,
            "start_position": start_pos,
            "end_position": end_pos,
            "created_at": datetime.now().isoformat()
        }
    
    def _generate_chunk_id(self, source_file: str, chunk_index: int) -> str:
        """
        Generate unique chunk ID.
        
        Args:
            source_file: Source filename
            chunk_index: Chunk index
            
        Returns:
            Unique chunk ID string
        """
        # Create a hash-based ID for uniqueness
        source_name = source_file.replace("_text.txt", "")
        id_string = f"{source_name}_{chunk_index}"
        
        # Create short hash for additional uniqueness
        hash_obj = hashlib.md5(id_string.encode())
        hash_short = hash_obj.hexdigest()[:8]
        
        return f"{source_name}_chunk_{chunk_index:04d}_{hash_short}"
    
    def process_file(self, text_file: str) -> Dict:
        """
        Process a single text file into chunks.
        
        Args:
            text_file: Path to text file
            
        Returns:
            Dictionary with processing results
        """
        result = {
            "filename": Path(text_file).name,
            "success": False,
            "num_chunks": 0,
            "error": None,
            "chunks": []
        }
        
        try:
            print(f"\n{'='*60}")
            print(f"Processing: {Path(text_file).name}")
            print(f"{'='*60}")
            
            # Read text file
            print("  [1/3] Reading text file...")
            with open(text_file, 'r', encoding='utf-8') as f:
                text = f.read()
            
            if not text or len(text) == 0:
                raise ValueError("Text file is empty")
            
            print(f"       ✓ Read {len(text)} characters, {len(text.split())} words")
            
            # Create chunks
            print("  [2/3] Creating chunks...")
            chunks = self.create_chunks(text, Path(text_file).name)
            
            if not chunks:
                raise ValueError("No chunks created")
            
            print(f"       ✓ Created {len(chunks)} chunks")
            
            # Validate chunks
            print("  [3/3] Validating chunks...")
            avg_size = sum(c["char_count"] for c in chunks) / len(chunks)
            print(f"       ✓ Average chunk size: {int(avg_size)} characters")
            print(f"       ✓ Chunk range: {min(c['char_count'] for c in chunks)} - {max(c['char_count'] for c in chunks)} chars")
            
            result["success"] = True
            result["num_chunks"] = len(chunks)
            result["chunks"] = chunks
            
            print(f"\n✅ SUCCESS! Created {len(chunks)} chunks")
            
        except Exception as e:
            result["error"] = str(e)
            print(f"\n❌ ERROR: {str(e)}")
            self.stats["errors"].append({
                "filename": Path(text_file).name,
                "error": str(e)
            })
        
        return result
    
    def process_all_files(self) -> List[Dict]:
        """
        Process all text files in the input directory.
        
        Returns:
            List of processing results
        """
        # Get all text files
        text_files = list(self.input_directory.glob("*_text.txt"))
        
        if not text_files:
            print(f"❌ No text files found in {self.input_directory}")
            return []
        
        print(f"\n{'='*60}")
        print(f"  BATCH CHUNKING: {len(text_files)} TEXT FILES")
        print(f"{'='*60}\n")
        
        results = []
        all_chunks = []
        
        # Process each file
        for idx, text_file in enumerate(text_files, 1):
            print(f"\n[{idx}/{len(text_files)}]", end=" ")
            result = self.process_file(str(text_file))
            results.append(result)
            
            # Collect all chunks
            if result["success"]:
                all_chunks.extend(result["chunks"])
            
            # Update stats
            self.stats["total_files_processed"] += 1
            if result["success"]:
                self.stats["successful"] += 1
                self.stats["total_chunks_created"] += result["num_chunks"]
            else:
                self.stats["failed"] += 1
        
        # Print summary
        self._print_summary()
        
        # Save outputs
        self._save_chunks(all_chunks)
        self._save_report(results)
        
        return results
    
    def _print_summary(self):
        """Print processing summary."""
        print("\n" + "="*60)
        print("  CHUNKING SUMMARY")
        print("="*60)
        print(f"Total files processed: {self.stats['total_files_processed']}")
        print(f"✅ Successful: {self.stats['successful']}")
        print(f"❌ Failed: {self.stats['failed']}")
        print(f"📦 Total chunks created: {self.stats['total_chunks_created']}")
        
        if self.stats["errors"]:
            print("\n⚠️  Errors:")
            for error in self.stats["errors"]:
                print(f"  - {error['filename']}: {error['error']}")
        
        print("="*60)
    
    def _save_chunks(self, chunks: List[Dict]):
        """Save all chunks to JSON file."""
        chunks_file = self.output_directory / "chunks.json"
        
        try:
            with open(chunks_file, 'w', encoding='utf-8') as f:
                json.dump(chunks, f, indent=2, ensure_ascii=False)
            print(f"\n📦 Chunks saved to: {chunks_file}")
            print(f"   Total: {len(chunks)} chunks")
        except Exception as e:
            print(f"\n⚠️  Could not save chunks: {str(e)}")
    
    def _save_report(self, results: List[Dict]):
        """Save processing report."""
        report_file = self.output_directory / "chunking_report.json"
        
        # Create summary statistics
        chunk_stats = {
            "total_chunks": self.stats["total_chunks_created"],
            "chunks_per_file": {},
            "avg_chunks_per_file": 0,
            "total_characters": 0,
            "total_words": 0
        }
        
        # Calculate per-file statistics
        for result in results:
            if result["success"]:
                chunk_stats["chunks_per_file"][result["filename"]] = result["num_chunks"]
                for chunk in result["chunks"]:
                    chunk_stats["total_characters"] += chunk["char_count"]
                    chunk_stats["total_words"] += chunk["word_count"]
        
        if self.stats["successful"] > 0:
            chunk_stats["avg_chunks_per_file"] = round(
                self.stats["total_chunks_created"] / self.stats["successful"], 1
            )
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "configuration": {
                "chunk_size": self.chunk_size,
                "overlap": self.overlap
            },
            "statistics": self.stats,
            "chunk_statistics": chunk_stats,
            "results": [
                {
                    "filename": r["filename"],
                    "success": r["success"],
                    "num_chunks": r["num_chunks"],
                    "error": r["error"]
                }
                for r in results
            ]
        }
        
        try:
            with open(report_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2)
            print(f"📄 Report saved to: {report_file}")
        except Exception as e:
            print(f"\n⚠️  Could not save report: {str(e)}")


if __name__ == "__main__":
    # Quick test
    chunker = TextChunker()
    print("\nTextChunker class loaded successfully!")
