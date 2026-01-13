#!/usr/bin/env python3
"""
Test script to chunk a single text file.

Usage:
    python codes/scripts/test_chunking.py
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from modules.text_chunker import TextChunker


def main():
    print("="*60)
    print("  TESTING CHUNKING MODULE - SINGLE FILE")
    print("="*60)
    
    # Initialize chunker
    chunker = TextChunker(
        chunk_size=1000,  # 1000 characters per chunk
        overlap=200       # 200 characters overlap
    )
    
    # Test with one file
    test_file = "data/processed/text/Hormone treatment of depression_text.txt"
    
    print(f"\nTesting with: {test_file}")
    
    # Check if file exists
    if not Path(test_file).exists():
        print(f"❌ Error: File not found: {test_file}")
        print("\nAvailable text files:")
        for txt_file in Path("data/processed/text").glob("*_text.txt"):
            print(f"  - {txt_file.name}")
        sys.exit(1)
    
    # Process the file
    result = chunker.process_file(test_file)
    
    # Print results
    print("\n" + "="*60)
    print("  TEST RESULTS")
    print("="*60)
    
    if result["success"]:
        print("✅ Test PASSED!")
        print(f"\nChunks Created: {result['num_chunks']}")
        
        # Show sample chunks
        print(f"\nSample Chunks (first 3):")
        for i, chunk in enumerate(result["chunks"][:3], 1):
            print(f"\n--- Chunk {i} ({chunk['chunk_id']}) ---")
            print(f"  Characters: {chunk['char_count']}")
            print(f"  Words: {chunk['word_count']}")
            print(f"  Position: {chunk['start_position']}-{chunk['end_position']}")
            print(f"  Text preview: {chunk['text'][:150]}...")
        
        # Statistics
        chunks = result["chunks"]
        avg_chars = sum(c['char_count'] for c in chunks) / len(chunks)
        avg_words = sum(c['word_count'] for c in chunks) / len(chunks)
        
        print(f"\n📊 Statistics:")
        print(f"  Total chunks: {len(chunks)}")
        print(f"  Avg characters/chunk: {int(avg_chars)}")
        print(f"  Avg words/chunk: {int(avg_words)}")
        print(f"  Smallest chunk: {min(c['char_count'] for c in chunks)} chars")
        print(f"  Largest chunk: {max(c['char_count'] for c in chunks)} chars")
        
        return 0
    else:
        print("❌ Test FAILED!")
        print(f"Error: {result['error']}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
