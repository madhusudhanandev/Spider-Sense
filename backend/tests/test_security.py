"""Tests for privacy redaction and upload size limits. Run with `pytest` from backend/."""
from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import app
from app.utils.sanitize import sanitize_ai_summary

client = TestClient(app)


def test_shared_summary_redacts_emails_and_phone_numbers():
    summary = "Victim jane.doe@example.com was called on +91 98765 43210 by a fake bank."
    cleaned = sanitize_ai_summary(summary)
    assert "jane.doe@example.com" not in cleaned
    assert "98765 43210" not in cleaned
    assert "[redacted-email]" in cleaned and "[redacted-number]" in cleaned
    assert "fake bank" in cleaned


def test_oversized_image_upload_is_rejected():
    too_big = b"0" * (get_settings().MAX_UPLOAD_MB * 1024 * 1024 + 1)
    response = client.post("/api/analyze/image", files={"file": ("big.png", too_big, "image/png")})
    assert response.status_code == 413


def test_unsupported_upload_type_is_rejected():
    response = client.post("/api/analyze/image", files={"file": ("note.txt", b"hello", "text/plain")})
    assert response.status_code == 415
