# OSINT Investigation Notebook

This Python utility extracts information from text. It looks for identifiers, dates, financial references, and address references, then returns structured data.

Pass text to `process_text()` or give the CLI a local text file. Results can be exported as JSON or plain text.

## Run

```sh
python investigation_notebook.py process-text path/to/notes.txt
```

Use the Python class directly:

```python
from investigation_notebook import InvestigationNotebook

notebook = InvestigationNotebook()
case = notebook.process_text("Contact: analyst@example.com. Event date: 2026-01-15.")
print(notebook.export_structured_notes(case, "json"))
```

## File handling

The CLI reads the input file from the local filesystem and prints results to the terminal. It does not make network requests or upload case data.

The `process_document()` method is not implemented. PDF, DOCX, DOC, and RTF extraction are not available in this Python module.

The browser-based Investigation Notebook at https://theosintvault.io/investigation-notebook is a separate application. This repository contains the Python utility, not that application's frontend.

## Tests

```sh
pytest
```
