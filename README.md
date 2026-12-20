# 🏥 MediCore-AI

### Clinical Document Intelligence & AI-Powered Decision Support Platform

MediCore-AI is an AI-powered clinical document intelligence and decision-support platform designed to process medical documents, extract structured clinical information, organize patient histories, and generate evidence-backed summaries for clinician review.

The project aims to combine modern backend engineering, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and agentic AI workflows to improve how clinical information is organized and accessed.

**Important:** MediCore-AI is an educational and research prototype. It is not designed to independently diagnose patients or prescribe medications. Clinical decisions must remain under qualified healthcare professionals.

---

## 🎯 Project Objectives

- Build a scalable Python backend using FastAPI.
- Manage synthetic patient records using PostgreSQL.
- Upload, validate, and process medical PDF documents.
- Extract structured clinical information from unstructured documents.
- Build advanced RAG pipelines for evidence-backed information retrieval.
- Implement LLM-powered clinical summarization.
- Develop stateful AI workflows using LangGraph.
- Evaluate extraction accuracy, retrieval quality, and response groundedness.
- Build a reliable, secure, and maintainable AI backend.

---

## 🚀 Core Capabilities

### 👤 Patient Management

- Create patient records.
- Retrieve all patient records.
- Retrieve individual patient records.
- Update patient information.
- Delete patient records.
- Validate patient data using Pydantic.
- Prevent duplicate patient codes.

### 🗄️ Database Integration

- PostgreSQL database integration.
- SQLAlchemy ORM.
- Database connection and session management.
- Environment-based database configuration.
- Patient database model.
- Automated database-backed API operations.

### 🔌 Backend API

- FastAPI application.
- RESTful API architecture.
- API versioning using `/api/v1`.
- Dependency Injection for database sessions.
- HTTP status-code handling.
- Interactive Swagger API documentation.

### 🧪 Automated Testing

- Pytest integration.
- FastAPI TestClient.
- SQLite-based isolated testing database.
- Database dependency overrides.
- Automated CRUD endpoint tests.
- Duplicate record and invalid input testing.
- Missing patient and error-response testing.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| API Server | Uvicorn |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Data Validation | Pydantic |
| Database Driver | Psycopg |
| Testing | Pytest, HTTPX |
| Test Database | SQLite |
| Version Control | Git, GitHub |
| Development Environment | VS Code, Python Virtual Environment |

### 🔮 Planned AI and Document Processing Stack

- PyMuPDF
- LangChain
- LangGraph
- Large Language Models
- Sentence Transformers
- Vector Search
- PostgreSQL with pgvector
- Hybrid RAG (BM25 + Vector Search)
- Reranking Models
- Streamlit

---

## 📂 Project Structure

```text
MediCore-AI/
│
├── backend/
│   └── app/
│       ├── api/
│       │   └── patients.py
│       │
│       ├── core/
│       │   └── config.py
│       │
│       ├── database/
│       │   ├── base.py
│       │   ├── connection.py
│       │   └── session.py
│       │
│       ├── models/
│       │   └── patient.py
│       │
│       ├── schemas/
│       │   └── patient.py
│       │
│       └── main.py
│
├── tests/
│   ├── conftest.py
│   └── test_api.py
│
├── data/
│   ├── synthetic_patients/
│   └── medical_knowledge/
│
├── evaluation/
│   ├── extraction/
│   └── conflicts/
│
├── scripts/
│
├── docs/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 📡 Current API Endpoints

Base URL: `http://127.0.0.1:8000`

### 🌐 General and Health

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Application health check |

### 👤 Patient Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/patients` | Create a patient |
| GET | `/api/v1/patients` | Retrieve all patients |
| GET | `/api/v1/patients/{patient_id}` | Retrieve a patient |
| PUT | `/api/v1/patients/{patient_id}` | Update a patient |
| DELETE | `/api/v1/patients/{patient_id}` | Delete a patient |

**Interactive API documentation:**

`http://127.0.0.1:8000/docs`

---

## 🧪 Testing

Automated tests are implemented using Pytest and FastAPI TestClient.

The test suite uses an isolated in-memory SQLite database through FastAPI dependency overrides, keeping automated tests separate from the PostgreSQL development database.

**Current test results:**

- Root endpoint: Passed
- Health endpoint: Passed
- Patient creation: Passed
- Retrieve all patients: Passed
- Retrieve patient by ID: Passed
- Nonexistent patient handling: Passed
- Patient update: Passed
- Patient deletion: Passed
- Duplicate patient code handling: Passed
- Invalid date validation: Passed
- Update nonexistent patient: Passed

**Total: 11 tests passed.**

Run the tests using:

```bash
python -m pytest -v
```

---

## 🛡️ Safety and Privacy

MediCore-AI follows these development principles:

- Uses synthetic patient data for development and testing.
- Does not independently diagnose medical conditions.
- Does not prescribe medications.
- Aims to provide evidence-backed information for clinician review.
- Keeps database credentials in environment variables.
- Separates automated test data from development database data.
- Plans to incorporate appropriate security, access control, and audit mechanisms.

---

## 📈 Development Progress

| Phase | Status |
|---|---|
| Project initialization and structure | ✅ Completed |
| Python backend configuration | ✅ Completed |
| FastAPI fundamentals and REST APIs | ✅ Completed |
| PostgreSQL database setup | ✅ Completed |
| SQLAlchemy integration | ✅ Completed |
| Patient database model | ✅ Completed |
| Pydantic patient schemas | ✅ Completed |
| Patient CRUD APIs | ✅ Completed |
| Swagger API testing | ✅ Completed |
| Automated testing with Pytest | ✅ Completed |
| SQLite testing configuration | ✅ Completed |
| Medical document management | ⏳ Upcoming |
| PDF upload and text extraction | ⏳ Upcoming |
| LLM integration | ⏳ Planned |
| Advanced RAG pipeline | ⏳ Planned |
| Agentic AI workflows | ⏳ Planned |
| Evaluation and deployment | ⏳ Planned |

---

## 🗺️ Upcoming Development Roadmap

1. **Medical Document Management:** Build document models, patient-document relationships, and document upload APIs.
2. **PDF Processing:** Validate PDF files and extract text using PyMuPDF.
3. **Clinical Information Extraction:** Convert unstructured medical documents into structured information.
4. **LLM Integration:** Implement structured outputs, prompt engineering, and tool calling.
5. **Advanced RAG:** Develop hybrid retrieval, metadata filtering, and reranking.
6. **Agentic AI:** Implement stateful clinical document workflows using LangGraph.
7. **Evaluation:** Measure extraction accuracy, retrieval quality, and groundedness.
8. **Production Readiness:** Improve security, reliability, monitoring, and deployment.

---

## 👨‍💻 Development Status

MediCore-AI is actively under development.

The initial backend foundation, PostgreSQL integration, patient management APIs, and automated testing infrastructure have been implemented and tested successfully.

The next development milestone is building the Medical Document Management System and PDF processing pipeline.
