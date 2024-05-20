import json
import os

import boto3
import pytest
from moto import mock_aws

from src.ami_id.index import create


@pytest.fixture(autouse=True)
def set_aws_region(monkeypatch):
    # Set AWS_REGION environment variable for the duration of the test
    monkeypatch.setenv("AWS_REGION", "us-east-1")


@mock_aws
def test_create_happy_path():
    ec2 = boto3.client("ec2", region_name="us-east-1")

    response = ec2.register_image(
        Name="TestImage",
        Architecture="x86_64",
        RootDeviceName="/dev/sda1",
        VirtualizationType="hvm",
        BlockDeviceMappings=[
            {
                "DeviceName": "/dev/sda1",
                "Ebs": {
                    "VolumeSize": 8,
                    "DeleteOnTermination": True,
                    "VolumeType": "gp2",
                },
            }
        ],
        Description="A test image",
    )
    image_id = response["ImageId"]

    event = {
        "ResourceProperties": {
            "OWNER_ID": "123456789012",
            "FILTERS": json.dumps([{"Name": "name", "Values": ["TestImage"]}]),
        }
    }
    context = {}
    ami_id = create(event, context)
    assert ami_id == image_id


@mock_aws
def test_create_image_id_not_returned():
    event = {
        "ResourceProperties": {
            "OWNER_ID": "123456789012",
            "FILTERS": json.dumps([{"Name": "name", "Values": ["NonExistentImage"]}]),
        }
    }
    context = {}

    with pytest.raises(RuntimeError):
        create(event, context)
