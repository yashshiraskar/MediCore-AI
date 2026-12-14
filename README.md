# MediCore-AI

Advanced AI-Powered Clinical Intelligence
and Decision Support Platform.

## Overview

MediCore-AI is an AI-powered platform designed
to process medical documents, extract structured
clinical information, build patient histories,
retrieve relevant medical evidence, and generate
evidence-backed clinical intelligence reports.

## Core Capabilities

- Intelligent Medical Document Processing
- Clinical Information Extraction
- Patient History Intelligence
- Advanced Hybrid RAG
- Agentic AI using LangGraph
- Medical Knowledge Graph
- FHIR-Compatible Data Representation
- AI Evaluation and Reliability
- Secure Backend Architecture

## Tech Stack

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

## Safety

MediCore-AI is a clinical decision-support
prototype. It does not replace qualified
healthcare professionals.

Development will use synthetic patient data.

## Project Status

**Current Milestone: Synthetic Dataset Development**

Completed:
- Initial repository setup and GitHub integration.
- Project diagnosis and failure-mode analysis.
- Created 4 synthetic patient records.
- Created expected extraction ground-truth files for all 4 patients.
- Added medication conflict ground truth for Patient 002.
- Implemented an automated dataset validation script.
- Successfully validated all 4 patients (4/4 passed).

In Progress:
- Expanding the synthetic patient dataset.
- Building labelled medical knowledge and retrieval datasets.
- Preparing the baseline document processing and extraction pipeline.

Planned:
- OCR and intelligent document processing.
- Hybrid Retrieval-Augmented Generation (RAG).
- LangGraph-based agentic workflows.
- Clinical evidence-linked summaries and evaluation.
- Production-ready backend and deployment.

**Note:** Advanced AI capabilities listed above are planned development goals, not yet implemented. The project uses synthetic patient data for development and testing.
