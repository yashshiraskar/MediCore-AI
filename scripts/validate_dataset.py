
import json
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset directories
PATIENTS_DIR = BASE_DIR / "data" / "synthetic_patients" / "generated"
EXTRACTION_DIR = BASE_DIR / "evaluation" / "extraction"
CONFLICT_DIR = BASE_DIR / "evaluation" / "conflicts"


def load_json(file_path):
    """Load a JSON file and return its contents."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_documents(patient):
    """Create a dictionary of documents using their document IDs."""
    documents = {}

    for document in patient["documents"]:
        document_id = document["document_id"]

        if document_id in documents:
            raise ValueError(f"Duplicate document ID: {document_id}")

        documents[document_id] = document

    return documents


def validate_extraction(patient_file, expected_file):
    """Validate expected extractions against original source documents."""

    patient = load_json(patient_file)
    expected = load_json(expected_file)

    assert patient["patient_id"] == expected["patient_id"], \
        "Patient ID mismatch"

    documents = get_documents(patient)

    # Validate expected document extractions
    for expected_doc in expected["expected_documents"]:
        document_id = expected_doc["document_id"]

        assert document_id in documents, \
            f"Missing document: {document_id}"

        source_document = documents[document_id]

        assert source_document["document_type"] == expected_doc["document_type"], \
            f"Document type mismatch: {document_id}"

        source_text = source_document["source_text"]

        for category, records in expected_doc["expected_extractions"].items():
            for record in records:
                quote = record["source_quote"]

                assert quote in source_text, \
                    f"Unsupported extraction quote: {quote}"

    # Validate missing-information evidence
    for missing in expected.get("missing_information", []):
        document_id = missing["document_id"]

        assert document_id in documents, \
            f"Missing document for missing-information label: {document_id}"

        source_text = documents[document_id]["source_text"]
        quote = missing["source_quote"]

        assert quote in source_text, \
            f"Unsupported missing-information quote: {quote}"

    print("  Extraction validation: PASSED")


def validate_conflicts(patient_file, conflict_file):
    """Validate expected conflicts against original source documents."""

    patient = load_json(patient_file)
    expected = load_json(conflict_file)

    assert patient["patient_id"] == expected["patient_id"], \
        "Conflict patient ID mismatch"

    documents = get_documents(patient)

    for conflict in expected["expected_conflicts"]:
        for record in conflict["records"]:
            document_id = record["document_id"]

            assert document_id in documents, \
                f"Missing conflict document: {document_id}"

            source_text = documents[document_id]["source_text"]
            quote = record["source_quote"]

            assert quote in source_text, \
                f"Unsupported conflict quote: {quote}"

    print("  Conflict validation: PASSED")


def main():
    print("Starting MediCore-AI dataset validation...")

    # Find every patient JSON file automatically
    patient_files = sorted(PATIENTS_DIR.glob("patient_*.json"))

    if not patient_files:
        print("No patient files found!")
        return

    passed = 0
    failed = 0

    for patient_file in patient_files:
        patient_name = patient_file.stem

        print(f"\nValidating {patient_name}...")

        expected_file = EXTRACTION_DIR / f"{patient_name}.expected.json"
        conflict_file = CONFLICT_DIR / f"{patient_name}.conflicts.json"

        try:
            # Every patient must have expected extraction labels
            if not expected_file.exists():
                raise FileNotFoundError(
                    f"Expected extraction file not found: {expected_file}"
                )

            validate_extraction(patient_file, expected_file)

            # Conflict labels are optional
            if conflict_file.exists():
                validate_conflicts(patient_file, conflict_file)
            else:
                print("  Conflict validation: SKIPPED (no conflict file)")

            passed += 1

        except (AssertionError, KeyError, ValueError,
                FileNotFoundError, json.JSONDecodeError) as error:

            failed += 1
            print(f"  VALIDATION FAILED: {error}")

    # Final summary
    print("\n" + "=" * 40)
    print("MEDICORE-AI DATASET VALIDATION SUMMARY")
    print("=" * 40)
    print(f"Total patients: {len(patient_files)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    if failed == 0:
        print("\nAll dataset validations passed!")
    else:
        print("\nSome dataset validations failed.")


if __name__ == "__main__":
    main()