# OSINT Investigation Notebook

A local Python utility for extracting common entities and organizing notes from investigative text.

## Run

```sh
python investigation_notebook.py process-text notes.txt
```

The entity extractor returns names, email addresses, phone numbers, domains, URLs, IP addresses, and social handles found in the supplied text.

## Tests

```sh
python -m pip install pytest
pytest
```
