# 📥 INPUT MODULE - IMPLEMENTATION PLAN

## 🎯 MODULE OVERVIEW

**Module Name:** Input Module (PDF Processing & Text Extraction)  
**Purpose:** Load medical papers (PDFs) and extract clean, structured text  
**Priority:** 🔴 HIGH - Foundation for entire pipeline  
**Estimated Time:** 2-3 days

---

## 📋 MODULE OBJECTIVES

### **What This Module Will Do:**
1. ✅ Load PDF files from `data/pdfs/` directory
2. ✅ Extract text content from each PDF
3. ✅ Clean and preprocess the extracted text
4. ✅ Validate text quality
5. ✅ Save processed text to `data/processed/`
6. ✅ Generate metadata for each document
7. ✅ Handle errors gracefully

### **What This Module Will NOT Do (Yet):**
- ❌ Text chunking (next module)
- ❌ Embedding generation (next module)
- ❌ Vector database storage (later module)
- ❌ Question answering (later module)

---

## 🏗️ MODULE ARCHITECTURE

### **Component Structure:**

```
codes/
├── modules/
│   └── pdf_processor.py          ← Main module (create this!)
│
├── utils/
│   └── text_cleaner.py           ← Helper utilities (create this!)
│
└── scripts/
    └── process_all_pdfs.py       ← Batch processing script (create this!)
```

### **Class Design:**

```python
# pdf_processor.py
class PDFProcessor:
    def __init__(self, pdf_directory, output_directory)
    def load_pdf(self, pdf_path) → str
    def extract_text(self, pdf_path) → str
    def clean_text(self, text) → str
    def validate_text(self, text) → bool
    def get_metadata(self, pdf_path) → dict
    def save_processed_text(self, text, filename)
    def process_single_pdf(self, pdf_path) → dict
    def process_all_pdfs() → list
```

---

## 📝 DETAILED IMPLEMENTATION PLAN

### **PHASE 1: Setup & Dependencies** ⏱️ 30 minutes

#### **Step 1.1: Install Required Libraries**

**Libraries Needed:**
```bash
pip install PyPDF2          # PDF text extraction
pip install pdfplumber      # Alternative PDF extraction (better for tables)
pip install python-magic    # File type validation
pip install tqdm            # Progress bars
```

**Or update requirements.txt:**
```txt
PyPDF2==3.0.1
pdfplumber==0.10.3
python-magic==0.4.27
tqdm==4.66.1
```

#### **Step 1.2: Verify Paper Directory**
```bash
# Check papers are in place
ls -lh data/pdfs/*.pdf
# Should show 9 papers
```

#### **Step 1.3: Create Output Directory**
```bash
mkdir -p data/processed/text
mkdir -p data/processed/metadata
```

**Expected Output Structure:**
```
data/
├── pdfs/                          # Input (9 PDF files)
└── processed/
    ├── text/                      # Extracted text files
    │   ├── paper1_text.txt
    │   ├── paper2_text.txt
    │   └── ...
    └── metadata/                  # Metadata JSON files
        ├── paper1_metadata.json
        ├── paper2_metadata.json
        └── ...
```

---

### **PHASE 2: Core PDF Processor Class** ⏱️ 2-3 hours

#### **Step 2.1: Create PDFProcessor Class**

**File:** `codes/modules/pdf_processor.py`

**Basic Structure:**
```python
import os
import PyPDF2
import pdfplumber
from pathlib import Path
from typing import Dict, List, Optional
import json
from datetime import datetime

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
        
        # Create output directories
        self.text_output.mkdir(parents=True, exist_ok=True)
        self.metadata_output.mkdir(parents=True, exist_ok=True)
        
        # Statistics
        self.stats = {
            "total_processed": 0,
            "successful": 0,
            "failed": 0,
            "errors": []
        }
```

#### **Step 2.2: Implement PDF Loading**

```python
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
    try:
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            
            # Validate PDF
            if len(pdf_reader.pages) == 0:
                raise ValueError(f"PDF has no pages: {pdf_path}")
            
            return pdf_reader
            
    except Exception as e:
        raise Exception(f"Error loading PDF {pdf_path}: {str(e)}")
```

#### **Step 2.3: Implement Text Extraction**

```python
def extract_text(self, pdf_path: str, method: str = "pypdf2") -> str:
    """
    Extract text from PDF using specified method.
    
    Args:
        pdf_path: Path to PDF file
        method: "pypdf2" or "pdfplumber"
        
    Returns:
        Extracted text as string
    """
    try:
        if method == "pypdf2":
            return self._extract_with_pypdf2(pdf_path)
        elif method == "pdfplumber":
            return self._extract_with_pdfplumber(pdf_path)
        else:
            raise ValueError(f"Unknown extraction method: {method}")
            
    except Exception as e:
        print(f"Error extracting text from {pdf_path}: {str(e)}")
        return ""

def _extract_with_pypdf2(self, pdf_path: str) -> str:
    """Extract text using PyPDF2."""
    pdf_reader = self.load_pdf(pdf_path)
    text = ""
    
    for page_num, page in enumerate(pdf_reader.pages):
        try:
            page_text = page.extract_text()
            text += f"\n\n--- Page {page_num + 1} ---\n\n"
            text += page_text
        except Exception as e:
            print(f"Error on page {page_num + 1}: {str(e)}")
            continue
    
    return text

def _extract_with_pdfplumber(self, pdf_path: str) -> str:
    """Extract text using pdfplumber (better for complex layouts)."""
    text = ""
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            try:
                page_text = page.extract_text()
                text += f"\n\n--- Page {page_num + 1} ---\n\n"
                text += page_text
            except Exception as e:
                print(f"Error on page {page_num + 1}: {str(e)}")
                continue
    
    return text
```

---

### **PHASE 3: Text Cleaning & Preprocessing** ⏱️ 2 hours

#### **Step 3.1: Create Text Cleaner Utility**

**File:** `codes/utils/text_cleaner.py`

```python
import re
from typing import Optional

class TextCleaner:
    """
    Utilities for cleaning and preprocessing extracted text.
    """
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean extracted text from PDF.
        
        Args:
            text: Raw extracted text
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove page numbers (common patterns)
        text = re.sub(r'\n\d+\n', '\n', text)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Fix common PDF extraction issues
        text = text.replace('ﬁ', 'fi')
        text = text.replace('ﬂ', 'fl')
        text = text.replace('�', '')
        
        # Remove excessive newlines
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    @staticmethod
    def remove_references(text: str) -> str:
        """
        Remove references section from paper.
        
        Args:
            text: Full paper text
            
        Returns:
            Text without references
        """
        # Common reference section headers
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
        
        return text
    
    @staticmethod
    def extract_abstract(text: str) -> Optional[str]:
        """
        Extract abstract from paper.
        
        Args:
            text: Full paper text
            
        Returns:
            Abstract text or None
        """
        # Try to find abstract
        abstract_pattern = r'Abstract[:\s]+(.*?)(?=\n\n|\nIntroduction|\nKeywords)'
        match = re.search(abstract_pattern, text, re.IGNORECASE | re.DOTALL)
        
        if match:
            return match.group(1).strip()
        
        return None
```

#### **Step 3.2: Add Cleaning to PDFProcessor**

```python
# In pdf_processor.py

from utils.text_cleaner import TextCleaner

class PDFProcessor:
    # ... (previous code)
    
    def clean_text(self, text: str, remove_refs: bool = True) -> str:
        """
        Clean extracted text.
        
        Args:
            text: Raw extracted text
            remove_refs: Whether to remove references section
            
        Returns:
            Cleaned text
        """
        # Basic cleaning
        text = TextCleaner.clean_text(text)
        
        # Remove references if requested
        if remove_refs:
            text = TextCleaner.remove_references(text)
        
        return text
```

---

### **PHASE 4: Metadata Extraction** ⏱️ 1 hour

#### **Step 4.1: Implement Metadata Extraction**

```python
# In pdf_processor.py

def get_metadata(self, pdf_path: str) -> Dict:
    """
    Extract metadata from PDF file.
    
    Args:
        pdf_path: Path to PDF file
        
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
        "num_characters": 0,
        "num_words": 0,
        "extraction_method": "pypdf2",
        "pdf_info": {}
    }
    
    try:
        # Get PDF info
        pdf_reader = self.load_pdf(pdf_path)
        metadata["num_pages"] = len(pdf_reader.pages)
        
        # Get PDF metadata if available
        if pdf_reader.metadata:
            pdf_info = {}
            if pdf_reader.metadata.title:
                pdf_info["title"] = pdf_reader.metadata.title
            if pdf_reader.metadata.author:
                pdf_info["author"] = pdf_reader.metadata.author
            if pdf_reader.metadata.subject:
                pdf_info["subject"] = pdf_reader.metadata.subject
            if pdf_reader.metadata.creator:
                pdf_info["creator"] = pdf_reader.metadata.creator
            metadata["pdf_info"] = pdf_info
        
    except Exception as e:
        metadata["error"] = str(e)
    
    return metadata
```

---

### **PHASE 5: Text Validation** ⏱️ 30 minutes

#### **Step 5.1: Implement Validation**

```python
# In pdf_processor.py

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
    validation["stats"] = {
        "num_characters": len(text),
        "num_words": len(text.split()),
        "num_lines": text.count('\n'),
        "avg_word_length": round(len(text) / max(len(text.split()), 1), 2)
    }
    
    # Check for gibberish (too many non-alphanumeric characters)
    alphanumeric = sum(c.isalnum() for c in text)
    ratio = alphanumeric / len(text) if len(text) > 0 else 0
    
    if ratio < 0.6:
        validation["warnings"].append("Text may contain extraction errors (low alphanumeric ratio)")
    
    return validation
```

---

### **PHASE 6: Main Processing Pipeline** ⏱️ 1 hour

#### **Step 6.1: Implement Single PDF Processing**

```python
# In pdf_processor.py

def process_single_pdf(self, pdf_path: str, 
                       extraction_method: str = "pypdf2") -> Dict:
    """
    Process a single PDF file.
    
    Args:
        pdf_path: Path to PDF file
        extraction_method: "pypdf2" or "pdfplumber"
        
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
        print(f"\nProcessing: {Path(pdf_path).name}")
        
        # Step 1: Extract text
        print("  - Extracting text...")
        raw_text = self.extract_text(pdf_path, method=extraction_method)
        
        # Step 2: Clean text
        print("  - Cleaning text...")
        clean_text = self.clean_text(raw_text)
        
        # Step 3: Validate
        print("  - Validating text...")
        validation = self.validate_text(clean_text)
        result["validation"] = validation
        
        if not validation["is_valid"]:
            raise ValueError(f"Validation failed: {validation['warnings']}")
        
        # Step 4: Get metadata
        print("  - Extracting metadata...")
        metadata = self.get_metadata(pdf_path)
        metadata.update(validation["stats"])
        result["metadata"] = metadata
        
        # Step 5: Save outputs
        print("  - Saving outputs...")
        base_name = Path(pdf_path).stem
        
        # Save text
        text_file = self.text_output / f"{base_name}_text.txt"
        with open(text_file, 'w', encoding='utf-8') as f:
            f.write(clean_text)
        result["output_files"]["text"] = str(text_file)
        
        # Save metadata
        metadata_file = self.metadata_output / f"{base_name}_metadata.json"
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        result["output_files"]["metadata"] = str(metadata_file)
        
        result["success"] = True
        print(f"  ✓ Success! {validation['stats']['num_words']} words extracted")
        
    except Exception as e:
        result["error"] = str(e)
        print(f"  ✗ Error: {str(e)}")
        self.stats["errors"].append({
            "filename": Path(pdf_path).name,
            "error": str(e)
        })
    
    return result
```

#### **Step 6.2: Implement Batch Processing**

```python
# In pdf_processor.py

def process_all_pdfs(self, extraction_method: str = "pypdf2") -> List[Dict]:
    """
    Process all PDF files in the directory.
    
    Args:
        extraction_method: "pypdf2" or "pdfplumber"
        
    Returns:
        List of processing results for each PDF
    """
    from tqdm import tqdm
    
    # Get all PDF files
    pdf_files = list(self.pdf_directory.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in {self.pdf_directory}")
        return []
    
    print(f"\nFound {len(pdf_files)} PDF files to process")
    print("="*60)
    
    results = []
    
    # Process each PDF
    for pdf_path in tqdm(pdf_files, desc="Processing PDFs"):
        result = self.process_single_pdf(str(pdf_path), extraction_method)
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
    print("PROCESSING SUMMARY")
    print("="*60)
    print(f"Total PDFs processed: {self.stats['total_processed']}")
    print(f"Successful: {self.stats['successful']}")
    print(f"Failed: {self.stats['failed']}")
    
    if self.stats["errors"]:
        print("\nErrors:")
        for error in self.stats["errors"]:
            print(f"  - {error['filename']}: {error['error']}")

def _save_report(self, results: List[Dict]):
    """Save processing report."""
    report_file = self.output_directory / "processing_report.json"
    report = {
        "timestamp": datetime.now().isoformat(),
        "statistics": self.stats,
        "results": results
    }
    
    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    
    print(f"\nReport saved to: {report_file}")
```

---

### **PHASE 7: Command-Line Script** ⏱️ 30 minutes

#### **Step 7.1: Create Processing Script**

**File:** `codes/scripts/process_all_pdfs.py`

```python
#!/usr/bin/env python3
"""
Script to process all PDF files in the data/pdfs directory.

Usage:
    python codes/scripts/process_all_pdfs.py
    python codes/scripts/process_all_pdfs.py --method pdfplumber
"""

import sys
import argparse
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from modules.pdf_processor import PDFProcessor

def main():
    parser = argparse.ArgumentParser(description='Process medical paper PDFs')
    parser.add_argument('--pdf-dir', default='data/pdfs',
                       help='Directory containing PDF files')
    parser.add_argument('--output-dir', default='data/processed',
                       help='Directory to save processed text')
    parser.add_argument('--method', choices=['pypdf2', 'pdfplumber'],
                       default='pypdf2',
                       help='PDF extraction method')
    
    args = parser.parse_args()
    
    # Initialize processor
    processor = PDFProcessor(
        pdf_directory=args.pdf_dir,
        output_directory=args.output_dir
    )
    
    # Process all PDFs
    results = processor.process_all_pdfs(extraction_method=args.method)
    
    # Exit with error code if any failed
    failed = sum(1 for r in results if not r["success"])
    sys.exit(1 if failed > 0 else 0)

if __name__ == "__main__":
    main()
```

---

## 🧪 TESTING PLAN

### **Test 1: Single PDF Processing**
```python
# Test script: codes/scripts/test_single_pdf.py

from modules.pdf_processor import PDFProcessor

processor = PDFProcessor()

# Test with one paper
result = processor.process_single_pdf("data/pdfs/Hormone treatment of depression.pdf")

print(f"Success: {result['success']}")
print(f"Words extracted: {result['validation']['stats']['num_words']}")
print(f"Output file: {result['output_files']['text']}")
```

### **Test 2: Text Quality**
```python
# Verify extracted text is readable
with open("data/processed/text/Hormone treatment of depression_text.txt") as f:
    text = f.read()
    print(f"First 500 characters:\n{text[:500]}")
```

### **Test 3: Batch Processing**
```python
# Process all 9 papers
from modules.pdf_processor import PDFProcessor

processor = PDFProcessor()
results = processor.process_all_pdfs()

# Check results
print(f"Processed: {len(results)}")
print(f"Successful: {sum(1 for r in results if r['success'])}")
```

---

## ✅ SUCCESS CRITERIA

Module is complete when:
- ✅ All 9 PDFs can be processed without errors
- ✅ Text files created in `data/processed/text/`
- ✅ Metadata JSON files created in `data/processed/metadata/`
- ✅ Each text file contains >1000 words
- ✅ Processing report generated
- ✅ Error handling works correctly
- ✅ Code is clean and documented

---

## 📊 EXPECTED OUTPUTS

After running the input module, you should have:

```
data/processed/
├── text/
│   ├── Hormone_treatment_of_depression_text.txt        (~30-40 KB)
│   ├── s10741-025-10551-w_text.txt                     (~50-60 KB)
│   ├── jegh.k.191028.001_text.txt                      (~15-20 KB)
│   ├── s40842-019-0080-0_text.txt                      (~20-25 KB)
│   ├── ... (9 total text files)
│
├── metadata/
│   ├── Hormone_treatment_of_depression_metadata.json
│   ├── s10741-025-10551-w_metadata.json
│   ├── ... (9 total metadata files)
│
└── processing_report.json                               (Summary report)
```

---

## 🚨 COMMON ISSUES & SOLUTIONS

### **Issue 1: PDF Text Extraction Errors**
**Solution:** Try pdfplumber instead of PyPDF2
```python
processor.process_single_pdf(pdf_path, extraction_method="pdfplumber")
```

### **Issue 2: Encoding Errors**
**Solution:** Ensure UTF-8 encoding everywhere
```python
with open(file, 'w', encoding='utf-8') as f:
    f.write(text)
```

### **Issue 3: Empty Text Extracted**
**Solution:** Check if PDF is image-based (needs OCR)
- Image-based PDFs require tesseract OCR
- For now, flag these papers for manual processing

---

## 📈 NEXT STEPS AFTER INPUT MODULE

Once input module is complete, you can proceed to:
1. **Chunking Module** - Split text into chunks
2. **Embedding Module** - Generate embeddings
3. **Vector DB Module** - Store in vector database
4. **Retrieval Module** - Search and retrieve
5. **QA Module** - Answer questions
6. **Hallucination Detection** - Verify answers

---

## 💡 TIPS FOR IMPLEMENTATION

1. **Start Small:** Test with 1-2 papers first
2. **Print Everything:** Add lots of print statements for debugging
3. **Save Intermediate Results:** Save raw text before cleaning
4. **Test Each Function:** Test each method independently
5. **Use Jupyter Notebook:** For interactive development
6. **Version Control:** Commit after each working phase
7. **Ask for Help:** If stuck, ask me!

---

## ⏱️ TIME ESTIMATE

| Phase | Task | Time |
|-------|------|------|
| 1 | Setup & Dependencies | 30 min |
| 2 | Core PDFProcessor Class | 2-3 hours |
| 3 | Text Cleaning | 2 hours |
| 4 | Metadata Extraction | 1 hour |
| 5 | Text Validation | 30 min |
| 6 | Main Pipeline | 1 hour |
| 7 | CLI Script | 30 min |
| Testing | Testing & Debugging | 2 hours |
| **TOTAL** | **9-10 hours** | **1-2 days** |

---

## 🎯 READY TO START?

**First Step:**
1. Create the directory structure
2. Install dependencies
3. Create `codes/modules/pdf_processor.py`
4. Start with Phase 2, Step 2.1

**Need help with any specific part? Just ask!** 🚀

---

**Created:** January 13, 2026  
**Module:** Input Module (PDF Processing)  
**Status:** 📋 Planning Complete - Ready to Implement
