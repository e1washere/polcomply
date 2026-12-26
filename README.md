# PolComply — invoice validation prototype

A Python toolkit exploring structured invoice validation for Poland's KSeF e-invoicing ecosystem. It demonstrates document validation, CSV-to-XML mapping, error localization, and a FastAPI validation endpoint.

## Architecture

```mermaid
flowchart LR
    A["CSV input"] --> B["XML mapper"]
    B --> C["XML document"]
    D["Uploaded XML"] --> C
    C --> E["XSD validator"]
    E --> F["Structured errors / report"]
```

## Local validation

Python 3.11+ recommended. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install lxml pandas typer rich pydantic pyyaml pytest
python -m polcomply.demo_cli polcomply/tests/golden/fa3/valid_fv_b2b.xml --schema polcomply/schemas/FA-3.xsd
```

A schema can be supplied explicitly. For sensitive invoices, use local processing rather than uploading real customer documents to a demo.

## Verification

```bash
python -m pytest -o addopts="" -q polcomply/tests/validators/ polcomply/tests/mapping/
```

The tests cover XML syntax, schema errors, CSV mapping and rejection of DOCTYPE declarations. The HTTP upload route has a 5 MiB limit.

| Path | Responsibility |
| --- | --- |
| `polcomply/validators/` | XSD validation and schema resolution |
| `polcomply/mapping/` | CSV-to-XML mapping |
| `polcomply/tests/` | Test fixtures and regression tests |
| `backend/` | FastAPI application and validation endpoint |
| `frontend/` | Web application prototype |

## Scope and limitations

This is a prototype, not an officially certified KSeF integration or tax-compliance guarantee. The bundled schema is a project fixture; confirm the official current schema and business rules independently before production use. Live KSeF transmission, payment, and deployment are not verified here.

Licensed under the [Business Source License 1.1](LICENSE). See the license terms before commercial use.
