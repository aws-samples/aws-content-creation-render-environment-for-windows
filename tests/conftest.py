from os import environ
from unittest.mock import MagicMock

import pytest

environ["AWS_REGION"] = "us-east-1"


@pytest.fixture(autouse=True)
def cr_helper_mocks(monkeypatch):
    """
    Mock the Custom Resource Helper
    """
    import crhelper

    monkeypatch.setattr(crhelper, "CfnResource", MagicMock())
