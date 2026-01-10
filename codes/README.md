# 📁 Codes Directory

This directory contains all Python code and notebooks for the project.

## 📂 Directory Structure

```
codes/
├── notebooks/           # Jupyter notebooks (.ipynb)
│   └── hallucination_detection_base_30percent.ipynb
│
├── modules/            # Reusable Python modules
│   ├── pdf_processor.py         # PDF ingestion
│   ├── chunker.py              # Text chunking
│   ├── embeddings.py           # Embedding generation
│   ├── vector_db.py            # Vector database
│   ├── rag_pipeline.py         # RAG pipeline
│   └── evaluator.py            # Evaluation metrics
│
├── utils/              # Utility functions
│   ├── helpers.py
│   └── visualization.py
│
└── scripts/            # Standalone scripts
    ├── process_pdfs.py
    └── run_evaluation.py
```

## 📝 File Organization

### **Notebooks** (`notebooks/`)
- Interactive Jupyter notebooks for development and testing
- Main notebook: `hallucination_detection_base_30percent.ipynb`

### **Modules** (`modules/`)
- Reusable Python classes and functions
- Each module handles a specific component of the pipeline

### **Utils** (`utils/`)
- Helper functions
- Visualization utilities
- Common utilities used across modules

### **Scripts** (`scripts/`)
- Standalone Python scripts
- Batch processing scripts
- Command-line tools

## 🚀 Usage

### Run Jupyter Notebook
```bash
cd codes
jupyter notebook
```

### Run as Python Script
```bash
python scripts/run_evaluation.py
```

### Import Modules
```python
from modules.pdf_processor import PDFProcessor
from modules.rag_pipeline import RAGPipeline
```

## 📋 Next Steps

1. Create modular Python classes in `modules/`
2. Develop main notebook in `notebooks/`
3. Add utility functions in `utils/`
4. Create execution scripts in `scripts/`
