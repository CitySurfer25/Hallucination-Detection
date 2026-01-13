#!/usr/bin/env python3
"""
Script to process all PDF files in the data/pdfs directory.

Usage:
    python codes/scripts/process_all_pdfs.py
    python codes/scripts/process_all_pdfs.py --pdf-dir data/pdfs
"""

import sys
import argparse
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from modules.pdf_processor import PDFProcessor


def main():
    parser = argparse.ArgumentParser(
        description='Process medical paper PDFs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python codes/scripts/process_all_pdfs.py
  python codes/scripts/process_all_pdfs.py --pdf-dir data/pdfs
  python codes/scripts/process_all_pdfs.py --output-dir data/processed
        """
    )
    
    parser.add_argument('--pdf-dir', 
                       default='data/pdfs',
                       help='Directory containing PDF files (default: data/pdfs)')
    parser.add_argument('--output-dir', 
                       default='data/processed',
                       help='Directory to save processed text (default: data/processed)')
    
    args = parser.parse_args()
    
    # Initialize processor
    processor = PDFProcessor(
        pdf_directory=args.pdf_dir,
        output_directory=args.output_dir
    )
    
    # Process all PDFs
    results = processor.process_all_pdfs()
    
    # Exit with error code if any failed
    if not results:
        print("\n❌ No PDFs were processed")
        return 1
    
    failed = sum(1 for r in results if not r["success"])
    
    if failed > 0:
        print(f"\n⚠️  {failed} PDF(s) failed to process")
        return 1
    else:
        print(f"\n✅ All {len(results)} PDFs processed successfully!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
