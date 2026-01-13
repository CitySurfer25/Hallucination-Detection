# 📁 Project Structure Overview

## Complete Directory Layout

```
Hallucination Detection/
│
├── 📁 codes/                          # ⭐ ALL CODE GOES HERE
│   ├── modules/                       # Python modules (classes)
│   │   ├── pdf_processor.py          # PDF ingestion
│   │   ├── chunker.py                # Text chunking
│   │   ├── embeddings.py             # Embedding generation
│   │   ├── vector_db.py              # Vector database
│   │   ├── rag_pipeline.py           # RAG implementation
│   │   └── evaluator.py              # Evaluation metrics
│   │
│   ├── utils/                         # Helper functions
│   │   ├── helpers.py                # Common utilities
│   │   └── visualization.py          # Plotting/visualization
│   │
│   ├── scripts/                       # Standalone scripts
│   │   ├── process_pdfs.py           # Batch PDF processing
│   │   └── run_evaluation.py         # Run evaluations
│   │
│   └── README.md                      # Code directory documentation
│
├── 📁 notebooks/                      # Jupyter notebooks
│   └── hallucination_detection_30percent.ipynb  # Main notebook
│
├── 📁 src/                            # Alternative source location
│
├── 📁 data/                           # Data storage
│   ├── pdfs/                          # Input PDF papers
│   ├── processed/                     # Processed text files
│   └── embeddings/                    # Saved embeddings (optional)
│
├── 📁 results/                        # Output results
│   ├── evaluations/                   # Evaluation reports
│   ├── comparisons/                   # Multi-LLM comparisons
│   └── visualizations/                # Generated plots
│
├── 📁 logs/                           # Execution logs
│
├── 📄 config.yaml                     # Configuration file
├── 📄 requirements.txt                # Python dependencies
├── 📄 .env                            # API keys (create this!)
│
├── 📄 API_SETUP.md                    # How to get API keys
├── 📄 INSTALLATION_COMPLETE.md        # Installation guide
├── 📄 PROJECT_STRUCTURE.md            # This file
│
├── 🐍 download_papers.py              # Download research papers
└── 🐍 verify_installation.py          # Check installation status
```

## 📂 Directory Purposes

### **codes/** - Main Code Directory ⭐
**Purpose:** All Python code and implementation
- `modules/` - Reusable Python classes (OOP approach)
- `utils/` - Helper functions and utilities
- `scripts/` - Standalone execution scripts

### **notebooks/** - Jupyter Notebooks
**Purpose:** Interactive development and demonstrations
- Main implementation notebook
- Experimental notebooks
- Demo notebooks

### **data/** - Data Storage
**Purpose:** Store input and processed data
- `pdfs/` - Original PDF research papers (input)
- `processed/` - Extracted and cleaned text
- `embeddings/` - Saved embedding vectors (optional)

### **results/** - Output Directory
**Purpose:** Store all outputs and results
- `evaluations/` - Evaluation metrics and scores
- `comparisons/` - LLM comparison results
- `visualizations/` - Generated charts and plots

### **logs/** - Logging
**Purpose:** Execution logs and debugging info

## 🎯 Where to Work

### **For 30% Implementation:**

#### **Option 1: Jupyter Notebook (Recommended)**
```
notebooks/hallucination_detection_30percent.ipynb
```
- All code in one place
- See results immediately
- Best for development and demo

#### **Option 2: Modular Python Files**
```
codes/modules/
├── pdf_processor.py
├── chunker.py
├── embeddings.py
├── vector_db.py
├── rag_pipeline.py
└── evaluator.py
```
- Better organization
- Reusable components
- Professional structure
- Then import into notebook

#### **Option 3: Hybrid (Best of Both)**
- Develop classes in `codes/modules/`
- Use them in notebook for demo
- Most flexible approach

## 🚀 Quick Start

### Work in Jupyter Notebook:
```bash
cd "Hallucination Detection/notebooks"
jupyter notebook hallucination_detection_30percent.ipynb
```

### Work with Python Modules:
```bash
cd "Hallucination Detection/codes"
# Edit modules in codes/modules/
python scripts/run_pipeline.py
```

### Import Modules in Notebook:
```python
import sys
sys.path.append('../codes')

from modules.pdf_processor import PDFProcessor
from modules.rag_pipeline import RAGPipeline
```

## 📋 File Naming Convention

- **Modules:** `lowercase_with_underscores.py`
- **Classes:** `PascalCase` (e.g., `PDFProcessor`)
- **Functions:** `snake_case` (e.g., `load_pdf`)
- **Notebooks:** `descriptive_name_with_underscores.ipynb`
- **Constants:** `UPPER_CASE` (e.g., `CHUNK_SIZE`)

## 🗂️ Organization Best Practices

1. **Keep related code together** - All PDF processing in one module
2. **Separate concerns** - Data loading ≠ Evaluation
3. **Use meaningful names** - Clear and descriptive
4. **Document everything** - Docstrings and comments
5. **Version control friendly** - One concept per file

## 📊 Current Status

✅ Created directories:
- `codes/` - Main code directory
- `codes/modules/` - Python modules
- `codes/utils/` - Utilities
- `codes/scripts/` - Scripts
- `notebooks/` - Jupyter notebooks
- `src/` - Alternative source

⏳ Next steps:
- Create Python modules in `codes/modules/`
- Create main notebook in `notebooks/`
- Implement 30% features

## 🎯 Recommended Workflow

**For Academic Project (30% Demo):**

1. **Start with Notebook** - Quick development
   - `notebooks/hallucination_detection_30percent.ipynb`
   - Put all code there initially

2. **Refactor to Modules** - If time permits
   - Extract classes to `codes/modules/`
   - Keep notebook clean for demo
   - Import modules in notebook

3. **Use Scripts** - For batch processing
   - `codes/scripts/` for automation
   - Process multiple papers at once

---

**Choose your approach and let's start coding!** 🚀
