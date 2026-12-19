from investigation_notebook import InvestigationNotebook


def test_phone_extraction_preserves_full_matches():
    notebook = InvestigationNotebook()
    entities = notebook._extract_entities("Call +1 (856) 371-0915 or 610-721-3058.")
    assert "+1 (856) 371-0915" in entities["phones"]
    assert "610-721-3058" in entities["phones"]
