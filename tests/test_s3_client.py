import os
import unittest
from unittest.mock import patch

from whatsapp_based_healthcare_assistant.config.s3_client import get_s3_client


class S3ClientTests(unittest.TestCase):
    @patch.dict(
        os.environ,
        {
            "AWS_ACCESS_KEY_ID": "minio-access",
            "AWS_SECRET_ACCESS_KEY": "minio-secret",
            "AWS_REGION": "us-east-1",
            "S3_ENDPOINT_URL": "http://localhost:9000",
        },
        clear=True,
    )
    @patch("whatsapp_based_healthcare_assistant.config.s3_client.boto3.client")
    def test_minio_endpoint_uses_path_style(self, boto_client):
        get_s3_client()

        options = boto_client.call_args.kwargs
        self.assertEqual(boto_client.call_args.args[0], "s3")
        self.assertEqual(options["endpoint_url"], "http://localhost:9000")
        self.assertEqual(options["config"].s3["addressing_style"], "path")

    @patch.dict(os.environ, {"AWS_REGION": "us-east-1"}, clear=True)
    @patch("whatsapp_based_healthcare_assistant.config.s3_client.boto3.client")
    def test_aws_client_does_not_set_custom_endpoint(self, boto_client):
        get_s3_client()

        options = boto_client.call_args.kwargs
        self.assertNotIn("endpoint_url", options)
        self.assertNotIn("config", options)


if __name__ == "__main__":
    unittest.main()
