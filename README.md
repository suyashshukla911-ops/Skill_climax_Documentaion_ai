# Document Classifier & Discrepancy Detector (Agentic AI)

## Problem Statement
This project addresses **Problem Statement 4 – Document Classifier + Discrepancy Detector** from the Autonomous Hacks Online Agentic Hackathon.

The objective is to analyze multiple documents, summarize them, compare their contents, detect inconsistencies or contradictions, and finally produce an alignment score with a clear explanation.

---

## Solution Overview
We built an **agentic AI system** that processes documents through a **multi-step autonomous workflow**.  
Each step is handled by a dedicated agent, ensuring modularity, explainability, and scalability.

Unlike traditional text-based systems, our solution accepts **real documents (PDFs / images)** and uses **OCR** to extract content before analysis.

---

## Agentic Workflow Architecture

1. **OCR Agent**
   - Accepts PDF or image documents
   - Extracts readable text using OCR and PDF parsing
   - Handles scanned and real-world documents

2. **Summarization Agent**
   - Summarizes each document independently
   - Handles empty or unreadable documents safely

3. **Comparison Agent**
   - Compares summaries across documents
   - Identifies common themes and overlapping concepts

4. **Discrepancy Detection Agent**
   - Detects missing content, topic mismatches, and inconsistencies
   - Flags unreadable or significantly different documents

5. **Alignment & Explanation Agent**
   - Computes an alignment score (0–100%)
   - Generates a human-readable explanation of the result

---

## Why This Is Agentic
- Multi-step reasoning pipeline
- Each agent performs a specific autonomous task
- State flows from one agent to the next
- Handles edge cases such as unreadable documents
- Produces explainable outputs, not black-box results

---

## Input
- 3 to 5 documents (PDF or image format)

## Output
- Individual document summaries
- Detected discrepancies
- Alignment score (percentage)
- Explanation of alignment result

---

## Tech Stack
- Python
- pytesseract (OCR)
- pdfplumber
- Pillow
- Regex-based NLP processing

---

## How to Run

1. Place documents inside the `uploads/` folder
2. Update document names in `main.py`
3. Run the project:
   ```bash
   python main.py
