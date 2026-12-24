# OSINT Investigation Notebook

A Python utility that extracts identifiers, dates, financial references, and address references from text files.

## Input and output

- **Input:** Text supplied to `process_text()`, or a local text file passed to the command line.
- **Output:** Structured data containing extracted entities, date references, financial markers, property references, and duplicate checks. Export is available as JSON or plain text.

## Privacy and storage

This repository contains Python code, not the browser application. The CLI reads the input file from the local filesystem and prints the result to the terminal. The code does not make network requests or use browser storage. It does not upload case data.

The `process_document()` method currently returns a pending status. PDF, DOCX, DOC, and RTF extraction is not implemented.

## Run

```sh
python investigation_notebook.py process-text path/to/notes.txt
```

Use the class directly to process text and export structured notes:

```python
from investigation_notebook import InvestigationNotebook

notebook = InvestigationNotebook()
case = notebook.process_text("Contact: analyst@example.com. Event date: 2026-01-15.")
print(notebook.export_structured_notes(case, "json"))
```

## What is in this repo

- `.env.example`, `.gitattributes`, `.gitignore`: repository settings.
- `.github/ISSUE_TEMPLATE/`: bug and feature request forms.
- `.github/workflows/ci.yml`: test workflow.
- `LICENSE`: license.
- `README.md`: project instructions.
- `SECURITY.md`: security reporting instructions.
- `investigation_notebook.py`: Python extraction and export code.
- `pyproject.toml`: package and pytest configuration.
- `tests/test_smoke.py`: smoke test for phone extraction.

Live site: https://theosintvault.io
