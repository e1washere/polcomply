"""Isolated test of the XML route without starting database or KSeF clients."""
from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.routers.validate import router

app = FastAPI()
app.include_router(router)
client = TestClient(app)

def test_rejects_large_upload():
    response = client.post("/api/validate/xml", files={"file": ("sample.xml", b"a" * (5 * 1024 * 1024 + 1), "text/xml")})
    assert response.status_code == 413

def test_rejects_non_xml_extension():
    response = client.post("/api/validate/xml", files={"file": ("sample.txt", b"test", "text/plain")})
    assert response.status_code == 400
