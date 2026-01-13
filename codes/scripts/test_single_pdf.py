#!/usr/bin/env python3
"""
Test script to process a single PDF file.

Usage:
    python codes/scripts/test_single_pdf.py
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from modules.pdf_processor import PDFProcessor


def main():
    print("="*60)
    print("  TESTING INPUT MODULE - SINGLE PDF")
    print("="*60)
    
    # Initialize processor
    processor = PDFProcessor()
    
    # Test with the Hormone Depression paper (smallest file)
    test_pdf = "data/pdfs/Hormone treatment of depression.pdf"
    
    print(f"\nTesting with: {test_pdf}")
    
    # Check if file exists
    if not Path(test_pdf).exists():
        print(f"❌ Error: File not found: {test_pdf}")
        print("\nAvailable PDFs:")
        for pdf in Path("data/pdfs").glob("*.pdf"):
            print(f"  - {pdf.name}")
        sys.exit(1)
    
    # Process the PDF
    result = processor.process_single_pdf(test_pdf)
    
    # Print results
    print("\n" + "="*60)
    print("  TEST RESULTS")
    print("="*60)
    
    if result["success"]:
        print("✅ Test PASSED!")
        print(f"\nExtracted Statistics:")
        print(f"  Words: {result['validation']['stats']['num_words']}")
        print(f"  Characters: {result['validation']['stats']['num_characters']}")
        print(f"  Lines: {result['validation']['stats']['num_lines']}")
        
        print(f"\nOutput Files:")
        print(f"  Text: {result['output_files']['text']}")
        print(f"  Metadata: {result['output_files']['metadata']}")
        
        # Show first 500 characters of extracted text
        text_file = result['output_files']['text']
        with open(text_file, 'r', encoding='utf-8') as f:
            text = f.read()
        
        print(f"\nFirst 500 characters of extracted text:")
        print("-"*60)
        print(text[:500])
        print("-"*60)
        
        return 0
    else:
        print("❌ Test FAILED!")
        print(f"Error: {result['error']}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
