"""
Installation Verification Script
Checks if all prerequisites are installed correctly
"""

import sys
import os
from pathlib import Path

print("=" * 70)
print("🔍 INSTALLATION VERIFICATION")
print("=" * 70)

all_checks_passed = True

# Check 1: Python Version
print("\n1️⃣  Checking Python Version...")
python_version = sys.version_info
print(f"   Python {python_version.major}.{python_version.minor}.{python_version.micro}")

if python_version >= (3, 9):
    print("   ✅ Python version OK")
else:
    print("   ❌ Python 3.9+ required")
    all_checks_passed = False

# Check 2: Core Packages
print("\n2️⃣  Checking Core Packages...")

packages = {
    'PyPDF2': 'PyPDF2',
    'sentence-transformers': 'sentence_transformers',
    'chromadb': 'chromadb',
    'openai': 'openai',
    'numpy': 'numpy',
    'pandas': 'pandas',
    'scikit-learn': 'sklearn',
    'python-dotenv': 'dotenv',
    'tqdm': 'tqdm'
}

for package_name, import_name in packages.items():
    try:
        __import__(import_name)
        print(f"   ✅ {package_name}")
    except ImportError:
        print(f"   ❌ {package_name} - Run: pip3 install {package_name}")
        all_checks_passed = False

# Check 3: Jupyter
print("\n3️⃣  Checking Jupyter...")
try:
    import jupyter
    import notebook
    print("   ✅ Jupyter Notebook installed")
except ImportError:
    print("   ❌ Jupyter not installed - Run: pip3 install jupyter notebook")
    all_checks_passed = False

# Check 4: API Key
print("\n4️⃣  Checking API Key...")
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')
if api_key and api_key.startswith('sk-') and len(api_key) > 20:
    print("   ✅ OpenAI API key found and valid format")
elif api_key and not api_key.startswith('sk-your'):
    print("   ⚠️  API key found but may be invalid format")
    print("   💡 OpenAI keys should start with 'sk-'")
else:
    print("   ⚠️  OpenAI API key not configured")
    print("   💡 Create a .env file with: OPENAI_API_KEY=sk-your-key")
    print("   💡 See API_SETUP.md for instructions")

# Check 5: Folder Structure
print("\n5️⃣  Checking Folder Structure...")
required_folders = ['data/pdfs', 'data/processed', 'results', 'logs']
for folder in required_folders:
    folder_path = Path(folder)
    if folder_path.exists():
        print(f"   ✅ {folder}/")
    else:
        print(f"   ⚠️  {folder}/ - Creating...")
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"   ✅ Created {folder}/")

# Check 6: PDF Papers
print("\n6️⃣  Checking Research Papers...")
pdf_folder = Path('data/pdfs')
if pdf_folder.exists():
    pdf_files = list(pdf_folder.glob('*.pdf'))
    if pdf_files:
        print(f"   ✅ Found {len(pdf_files)} PDF file(s)")
        for pdf in pdf_files[:5]:  # Show first 5
            size_mb = pdf.stat().st_size / (1024 * 1024)
            print(f"      - {pdf.name} ({size_mb:.2f} MB)")
    else:
        print("   ⚠️  No PDF files found")
        print("   💡 Run: python3 download_papers.py")
        print("   💡 Or manually download papers to data/pdfs/")
else:
    print("   ❌ data/pdfs folder not found")

# Check 7: Disk Space
print("\n7️⃣  Checking Disk Space...")
try:
    import shutil
    total, used, free = shutil.disk_usage("/")
    free_gb = free // (2**30)
    if free_gb >= 5:
        print(f"   ✅ {free_gb} GB free space available")
    else:
        print(f"   ⚠️  Only {free_gb} GB free (5 GB recommended)")
except Exception as e:
    print(f"   ⚠️  Could not check disk space: {e}")

# Summary
print("\n" + "=" * 70)
if all_checks_passed:
    print("✅ ALL CHECKS PASSED!")
    print("=" * 70)
    print("\n🚀 You're ready to start implementation!")
    print("\nNext steps:")
    print("  1. If PDFs missing: python3 download_papers.py")
    print("  2. If API key missing: Create .env file (see API_SETUP.md)")
    print("  3. Start Jupyter: jupyter notebook")
    print("  4. Open: hallucination_detection_base_30percent.ipynb")
else:
    print("⚠️  SOME CHECKS FAILED")
    print("=" * 70)
    print("\nPlease fix the issues above before proceeding.")

print("\n" + "=" * 70)
