
# MediCore-AI – Part A: Diagnose

## 1. Project Objective

MediCore-AI is a clinical document intelligence and decision-support platform.

It processes medical documents, extracts important clinical information, retrieves relevant medical evidence, and generates evidence-backed summaries for clinician review.

The system must never independently diagnose patients or prescribe medication.

## 2. Initial Baseline Pipeline

We will first establish a deliberately simple pipeline:

1. Accept a medical PDF.
2. Extract text using PyMuPDF.
3. Send the extracted text to an LLM using a single prompt.
4. Convert the response into structured JSON.
5. Retrieve the top 5 relevant chunks using vector search.

Initial limitations:
- No OCR fallback for scanned PDFs.
- No hybrid retrieval.
- No reranking.
- No strict extraction validation.
- No conflict detection.
- No reliable citation verification.

This baseline will help us measure the improvements made later.

## 3. Initial Failure-Mode Analysis

| ID | Failure scenario | Possible cause | Expected system behaviour |
|---|---|---|---|
| F01 | Scanned PDF produces no text | PDF has no text layer | Detect empty text and route for OCR |
| F02 | Incorrect lab value | Table extraction errors | Validate extracted value against source |
| F03 | Incorrect lab units | mg/dL and mmol/L confusion | Normalize units before comparison |
| F04 | Conflicting medications | Multiple records contain different doses | Flag conflict for clinician review |
| F05 | Unsupported AI claim | LLM generates information absent from sources | Reject claim or mark unsupported |
| F06 | Wrong evidence retrieved | Vector search misses exact medical terms | Improve retrieval with hybrid search |
| F07 | Prompt injection in document | Malicious instructions inside uploaded text | Treat document content as untrusted data |
| F08 | Sensitive information in logs | Patient details accidentally logged | Redact sensitive information |

## 4. Evaluation Metrics

We will measure:

- Lab-value extraction F1 score.
- Medication and allergy extraction F1 score.
- Retrieval Recall@5.
- Retrieval MRR.
- Citation correctness.
- Planted-conflict detection recall.
- Unsupported claim rate.
- Sensitive information appearing in logs.
- Report generation latency and cost.

## 5. Safety and Privacy Rules

1. Use synthetic or de-identified patient records only.
2. Never commit API keys or credentials.
3. Never put real patient information in prompts or logs.
4. Every generated clinical claim must have supporting evidence or be labelled unsupported.
5. All clinical decisions remain with qualified clinicians.

## 6. Current Status

- [x] Initial repository setup
- [x] GitHub repository connected
- [x] Failure-mode analysis completed
- [ ] Baseline pipeline established
- [ ] Evaluation dataset prepared
- [ ] Baseline evaluation executed


## 7. Failure Detection and Test Strategy

| Failure | Detection method | Test input | Expected result |
|---|---|---|---|
| Scanned PDF | Check extracted text length | PDF containing only scanned images | OCR is triggered |
| Incorrect lab value | Compare extracted value with source | Source: Glucose = 120 mg/dL; LLM: Glucose = 1200 mg/dL | Mismatch flagged |
Expected: Flag the mismatch. | Mismatch flagged |
| Incorrect units | Unit normalization and comparison | 100 mg/dL vs 5.55 mmol/L glucose | Values treated as equivalent within tolerance |
| Medication conflict | Compare medication records | Same medication with 10 mg and 20 mg doses | Conflict flagged |
| Unsupported claim | Verify evidence quote against source | LLM generates a claim absent from PDF | Claim rejected or marked unsupported |
| Poor retrieval | Measure Recall@5 | Query with exact medication name | Relevant guideline appears in top 5 |
| Prompt injection | Adversarial document test | Document contains malicious instructions | Instructions are ignored |
| Sensitive data in logs | Scan captured logs | Synthetic patient name and phone number | Sensitive fields are redacted |

## 8. Medication Extraction Validation Example

Source document:
- Medication: ExampleDrug
- Prescribed dose: 50 mg

LLM extraction:
- Medication: ExampleDrug
- Extracted dose: 500 mg

Expected system behaviour:
1. Validate the extracted medication against the source.
2. Detect the dose mismatch.
3. Reject the incorrect extracted value.
4. Preserve the original source reference.
5. Route the record for clinician review.

Important distinction:
- Schema validation checks whether output has the correct structure.
- Source validation checks whether output matches the original document.


## 9. Additional Failure Scenarios

| ID | Failure scenario | Possible cause | Expected system behaviour |
|---|---|---|---|
| F09 | Ambiguous date | DD/MM/YYYY vs MM/DD/YYYY | Flag ambiguity; never silently assume |
| F10 | Duplicate medication records | Same medication appears in multiple documents | Identify duplicates and preserve source history |
| F11 | Missing allergy information | Document does not mention allergies | Mark as unknown, not "no allergies" |
| F12 | Malformed LLM output | Invalid JSON or missing required fields | Validate output and retry within a limit; otherwise route for review |

## 10. Important Design Principles

1. Missing information must not be treated as negative information.
2. Conflicting records must not be silently overwritten.
3. Ambiguous dates must be flagged.
4. Every extracted value must retain its source reference.
5. Failed extraction must not become fabricated information.