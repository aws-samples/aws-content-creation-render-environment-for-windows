from unittest.mock import patch

import pytest

from src.fsx.fsx import create, helper


@pytest.fixture
def mock_describe_file_systems():
    with patch("src.fsx.fsx.describe_file_systems") as mock_describe_file_systems:
        mock_describe_file_systems.return_value = (
            "example.fsx.amazonaws.com",
            "192.168.1.1",
        )
        yield mock_describe_file_systems


def test_create_updates_helper_data_with_fsx_details(mock_describe_file_systems):
    event = {
        "RequestType": "Create",
        "ResourceProperties": {"FSxFileSystemId": "fs-12345678"},
    }
    context = {}

    helper.Data.clear()

    create(event, context)

    expected_data = {
        "FSxDNSName": "example.fsx.amazonaws.com",
        "FSxPrivateIP": "192.168.1.1",
    }
    assert helper.Data == expected_data
