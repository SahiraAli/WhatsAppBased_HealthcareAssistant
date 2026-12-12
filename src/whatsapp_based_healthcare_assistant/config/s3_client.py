import os
import boto3
from botocore.config import Config
from dotenv import load_dotenv

load_dotenv()


def get_s3_client():
    """Create an S3 client for AWS S3 or an S3-compatible endpoint such as MinIO."""
    client_options = {
        "aws_access_key_id": os.getenv("AWS_ACCESS_KEY_ID"),
        "aws_secret_access_key": os.getenv("AWS_SECRET_ACCESS_KEY"),
        "region_name": os.getenv("AWS_REGION"),
    }

    endpoint_url = os.getenv("S3_ENDPOINT_URL")
    if endpoint_url:
        client_options["endpoint_url"] = endpoint_url
        client_options["config"] = Config(s3={"addressing_style": "path"})

    return boto3.client("s3", **client_options)
