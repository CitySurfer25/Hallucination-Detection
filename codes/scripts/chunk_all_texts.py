#!/usr/bin/env python3
"""
Script to chunk all text files in the processed directory.

Usage:
    python codes/scripts/chunk_all_texts.py
    python codes/scripts/chunk_all_texts.py --chunk-size 1500 --overlap 300
"""

import sys
import argparse
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from modules.text_chunker import TextChunker


def main():
    parser = argparse.ArgumentParser(
        description='Chunk medical paper texts for RAG pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python codes/scripts/chunk_all_texts.py
  python codes/scripts/chunk_all_texts.py --chunk-size 1500
  python codes/scripts/chunk_all_texts.py --chunk-size 1000 --overlap 200
        """
    )
    
    parser.add_argument('--chunk-size',
                       type=int,
                       default=1000,
                       help='Target size for each chunk in characters (default: 1000)')
    parser.add_argument('--overlap',
                       type=int,
                       default=200,
                       help='Number of characters to overlap (default: 200)')
    parser.add_argument('--input-dir',
                       default='data/processed/text',
                       help='Directory containing text files (default: data/processed/text)')
    parser.add_argument('--output-dir',
                       default='data/processed/chunks',
                       help='Directory to save chunks (default: data/processed/chunks)')
    
    args = parser.parse_args()
    
    # Initialize chunker
    chunker = TextChunker(
        chunk_size=args.chunk_size,
        overlap=args.overlap,
        input_directory=args.input_dir,
        output_directory=args.output_dir
    )
    
    # Process all text files
    results = chunker.process_all_files()
    
    # Exit with error code if any failed
    if not results:
        print("\n❌ No text files were processed")
        return 1
    
    failed = sum(1 for r in results if not r["success"])
    
    if failed > 0:
        print(f"\n⚠️  {failed} file(s) failed to process")
        return 1
    else:
        print(f"\n✅ All {len(results)} files chunked successfully!")
        print(f"📦 Total chunks created: {chunker.stats['total_chunks_created']}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
