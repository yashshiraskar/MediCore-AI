# 🏥 MediCore-AI

**AI-Powered Clinical Intelligence and Decision Support Platform**

## 📌 Overview

MediCore-AI is an AI-powered clinical intelligence platform designed to process medical documents, extract structured clinical information, build patient histories, retrieve relevant medical evidence, and generate evidence-backed clinical intelligence reports.

The goal is to develop a reliable, explainable, and evaluation-driven AI system that assists healthcare professionals in reviewing clinical information.

## 🚀 Core Capabilities

- Intelligent Medical Document Processing
- Clinical Information Extraction
- Patient History Intelligence
- Advanced Hybrid RAG
- Agentic AI using LangGraph
- Medical Knowledge Graph
- FHIR-Compatible Data Representation
- AI Evaluation and Reliability
- Secure Backend Architecture

## 🛠️ Tech Stack

- Python
- FastAPI
- PostgreSQL
- pgvector
- SQLAlchemy
- LangChain
- LangGraph
- Transformers
- Sentence Transformers
- Streamlit
- Docker

## 🛡️ Safety and Responsible AI

MediCore-AI is an educational clinical decision-support prototype.

- It does not independently diagnose patients.
- It does not prescribe medications.
- It is designed to assist, not replace, qualified healthcare professionals.
- Development and testing use synthetic patient data only.

## 📊 Project Status

**Current Milestone: Synthetic Dataset Development**

### ✅ Completed

- Initial repository setup and GitHub integration.
- Project diagnosis and failure-mode analysis.
- Created 4 synthetic patient records.
- Created expected extraction ground-truth files for all 4 patients.
- Added medication conflict ground truth for Patient 002.
- Implemented an automated dataset validation script.
- Successfully validated all 4 patients (4/4 passed).

### 🔄 In Progress

- Expanding the synthetic patient dataset.
- Building labelled medical knowledge and retrieval datasets.
- Preparing the baseline document processing and extraction pipeline.

### 🔮 Planned

- OCR and intelligent document processing.
- Hybrid Retrieval-Augmented Generation (RAG).
- LangGraph-based agentic workflows.
- Clinical evidence-linked summaries and evaluation.
- Production-ready backend and deployment.

---

**Note:** Advanced AI capabilities listed above are planned development goals, not yet implemented. The project uses synthetic patient data for development and testing.