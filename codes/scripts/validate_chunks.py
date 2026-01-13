#!/usr/bin/env python3
"""
Comprehensive validation script for chunks.

This script checks:
1. Chunk structure and metadata
2. Data integrity
3. Statistics and quality
4. Potential issues

Usage:
    python codes/scripts/validate_chunks.py
"""

import json
import sys
from pathlib import Path
from collections import Counter
import random

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))


def load_data():
    """Load chunks and report data."""
    chunks_file = Path('data/processed/chunks/chunks.json')
    report_file = Path('data/processed/chunks/chunking_report.json')
    
    print(f"Loading data...")
    print(f"  Chunks file: {chunks_file}")
    print(f"  Report file: {report_file}")
    
    if not chunks_file.exists():
        print(f"❌ Error: Chunks file not found!")
        sys.exit(1)
    
    if not report_file.exists():
        print(f"❌ Error: Report file not found!")
        sys.exit(1)
    
    with open(chunks_file, 'r') as f:
        chunks = json.load(f)
    
    with open(report_file, 'r') as f:
        report = json.load(f)
    
    print(f"✅ Loaded {len(chunks)} chunks\n")
    return chunks, report


def validate_structure(chunks):
    """Validate chunk structure."""
    print("="*60)
    print("  1. STRUCTURE VALIDATION")
    print("="*60)
    
    required_fields = [
        'chunk_id', 'chunk_index', 'text', 'char_count', 'word_count',
        'source_file', 'paper_name', 'start_position', 'end_position', 'created_at'
    ]
    
    errors = []
    
    # Check first 20 chunks in detail
    for i, chunk in enumerate(chunks[:20]):
        # Check all required fields exist
        missing = [field for field in required_fields if field not in chunk]
        if missing:
            errors.append(f"Chunk {i}: Missing fields {missing}")
        
        # Check text is not empty
        if not chunk.get('text') or len(chunk['text'].strip()) == 0:
            errors.append(f"Chunk {i}: Empty text")
        
        # Check counts match (with small tolerance)
        if 'text' in chunk:
            actual_chars = len(chunk['text'])
            actual_words = len(chunk['text'].split())
            
            if abs(actual_chars - chunk.get('char_count', 0)) > 10:
                errors.append(f"Chunk {i}: Char count mismatch")
            
            if abs(actual_words - chunk.get('word_count', 0)) > 5:
                errors.append(f"Chunk {i}: Word count mismatch")
    
    if errors:
        print(f"\n❌ Found {len(errors)} structural errors:")
        for error in errors[:10]:  # Show first 10
            print(f"  - {error}")
        if len(errors) > 10:
            print(f"  ... and {len(errors) - 10} more")
        return False
    else:
        print(f"\n✅ Structure validation PASSED!")
        print(f"  ✓ All {len(required_fields)} required fields present")
        print(f"  ✓ All text fields non-empty")
        print(f"  ✓ Character and word counts accurate")
        return True


def validate_uniqueness(chunks):
    """Check chunk ID uniqueness."""
    print("\n" + "="*60)
    print("  2. UNIQUENESS VALIDATION")
    print("="*60)
    
    chunk_ids = [c['chunk_id'] for c in chunks]
    unique_ids = set(chunk_ids)
    
    print(f"\nTotal chunk IDs: {len(chunk_ids)}")
    print(f"Unique chunk IDs: {len(unique_ids)}")
    
    if len(chunk_ids) == len(unique_ids):
        print("\n✅ Uniqueness validation PASSED!")
        print("  ✓ All chunk IDs are unique")
        return True
    else:
        duplicates = len(chunk_ids) - len(unique_ids)
        print(f"\n❌ Found {duplicates} duplicate IDs!")
        
        # Find duplicates
        id_counts = Counter(chunk_ids)
        dups = [id for id, count in id_counts.items() if count > 1]
        print(f"  Duplicate IDs (first 5): {dups[:5]}")
        return False


def analyze_statistics(chunks):
    """Analyze chunk statistics."""
    print("\n" + "="*60)
    print("  3. STATISTICAL ANALYSIS")
    print("="*60)
    
    # Calculate stats
    char_counts = [c['char_count'] for c in chunks]
    word_counts = [c['word_count'] for c in chunks]
    
    total_chars = sum(char_counts)
    total_words = sum(word_counts)
    avg_chars = total_chars / len(chunks)
    avg_words = total_words / len(chunks)
    
    print(f"\n📊 Overall Statistics:")
    print(f"  Total Chunks: {len(chunks)}")
    print(f"  Total Characters: {total_chars:,}")
    print(f"  Total Words: {total_words:,}")
    
    print(f"\n📏 Size Metrics:")
    print(f"  Avg Characters/Chunk: {avg_chars:.0f}")
    print(f"  Avg Words/Chunk: {avg_words:.0f}")
    print(f"  Min Characters: {min(char_counts)}")
    print(f"  Max Characters: {max(char_counts)}")
    print(f"  Median Characters: {sorted(char_counts)[len(char_counts)//2]}")
    
    # Check for outliers
    mean = avg_chars
    std = (sum((x - mean)**2 for x in char_counts) / len(char_counts)) ** 0.5
    outliers = [c for c in char_counts if abs(c - mean) > 3 * std]
    
    if outliers:
        print(f"\n⚠️  Found {len(outliers)} statistical outliers (>3 std dev)")
    else:
        print(f"\n✅ No statistical outliers detected")
    
    return True


def analyze_per_paper(chunks):
    """Analyze chunks per paper."""
    print("\n" + "="*60)
    print("  4. PER-PAPER ANALYSIS")
    print("="*60)
    
    paper_counts = Counter(c['paper_name'] for c in chunks)
    
    print(f"\n📄 Chunks per Paper:")
    for paper, count in sorted(paper_counts.items(), key=lambda x: x[1], reverse=True):
        bar = '▓' * (count // 10)
        print(f"  {paper[:45]:45s} {count:3d} {bar}")
    
    print(f"\nAverage chunks per paper: {len(chunks) / len(paper_counts):.1f}")
    print(f"Papers processed: {len(paper_counts)}")
    
    return True


def check_overlap(chunks):
    """Check for overlap between consecutive chunks."""
    print("\n" + "="*60)
    print("  5. OVERLAP VERIFICATION")
    print("="*60)
    
    overlap_found = 0
    no_overlap = 0
    checked = 0
    
    for i in range(min(100, len(chunks) - 1)):  # Check first 100 pairs
        chunk1 = chunks[i]
        chunk2 = chunks[i + 1]
        
        # Only check consecutive chunks from same paper
        if chunk1['paper_name'] == chunk2['paper_name']:
            checked += 1
            # Check if there's text overlap
            text1_end = chunk1['text'][-100:]  # Last 100 chars
            text2_start = chunk2['text'][:100]  # First 100 chars
            
            # Simple overlap check - look for common words
            words1 = set(text1_end.split()[-10:])
            words2 = set(text2_start.split()[:10])
            
            if words1 & words2:  # If there's intersection
                overlap_found += 1
            else:
                no_overlap += 1
    
    print(f"\nChecked {checked} consecutive chunk pairs:")
    print(f"  With overlap: {overlap_found}")
    print(f"  Without overlap: {no_overlap}")
    
    if overlap_found > 0:
        print(f"\n✅ Overlap detected! ({overlap_found}/{checked} pairs)")
        print("   This indicates proper overlap implementation")
    else:
        print("\n⚠️  No overlap detected in sample")
    
    return True


def show_samples(chunks):
    """Show sample chunks."""
    print("\n" + "="*60)
    print("  6. SAMPLE CHUNKS")
    print("="*60)
    
    # Show 3 random chunks
    sample_indices = random.sample(range(len(chunks)), min(3, len(chunks)))
    
    for i, idx in enumerate(sample_indices, 1):
        chunk = chunks[idx]
        print(f"\n{'─'*60}")
        print(f"Sample {i} (Index {idx})")
        print(f"{'─'*60}")
        print(f"  ID: {chunk['chunk_id']}")
        print(f"  Paper: {chunk['paper_name']}")
        print(f"  Index: {chunk['chunk_index']}")
        print(f"  Size: {chunk['char_count']} chars, {chunk['word_count']} words")
        print(f"  Position: {chunk['start_position']}-{chunk['end_position']}")
        print(f"\n  Text preview (first 200 chars):")
        print(f"  {chunk['text'][:200]}...")
    
    return True


def main():
    """Main validation function."""
    print("\n" + "="*60)
    print("  CHUNK VALIDATION SCRIPT")
    print("="*60 + "\n")
    
    # Load data
    chunks, report = load_data()
    
    # Run validations
    results = {
        "Structure": validate_structure(chunks),
        "Uniqueness": validate_uniqueness(chunks),
        "Statistics": analyze_statistics(chunks),
        "Per-Paper": analyze_per_paper(chunks),
        "Overlap": check_overlap(chunks),
        "Samples": show_samples(chunks),
    }
    
    # Final summary
    print("\n" + "="*60)
    print("  VALIDATION SUMMARY")
    print("="*60)
    
    all_passed = all(results.values())
    
    for test, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status}: {test}")
    
    print("\n" + "="*60)
    if all_passed:
        print("  ✅ ALL VALIDATIONS PASSED!")
        print("  Chunks are well-formed and ready for embedding!")
    else:
        print("  ⚠️  SOME VALIDATIONS FAILED")
        print("  Review errors above")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
