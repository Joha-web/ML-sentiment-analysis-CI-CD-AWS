import pytest
from unittest.mock import MagicMock, patch
import sys

# Mock transformers before app.main is imported
mock_pipeline = MagicMock()
mock_classifier = MagicMock()
mock_classifier.return_value = [{"label": "POSITIVE", "score": 0.9876}]
mock_pipeline.return_value = mock_classifier

sys.modules['transformers'] = MagicMock(pipeline=mock_pipeline)
sys.modules['torch'] = MagicMock()

@pytest.fixture(autouse=True)
def mock_static_files(monkeypatch):
    """Mock StaticFiles to avoid needing app/static directory during tests"""
    from unittest.mock import MagicMock
    monkeypatch.setattr("app.main.StaticFiles", MagicMock())
