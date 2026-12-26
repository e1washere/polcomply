"""Regression tests for XML parser hardening."""
from polcomply.validators.xsd import XSDValidator

def test_doctype_is_rejected(tmp_path):
    path = tmp_path / "test.xsd"
    path.write_text('<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:element name="root" type="xs:string"/></xs:schema>')
    validator = XSDValidator(path)
    assert validator.validate(b"<root>hello</root>") == []
    errors = validator.validate(b'<!DOCTYPE root [<!ENTITY x "test">]><root>&x;</root>')
    assert errors[0].code == "XML_DOCTYPE_FORBIDDEN"
