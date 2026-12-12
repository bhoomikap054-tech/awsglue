
import boto3
import json
from botocore.exceptions import ClientError


def get_secret():

    # Secret configuration
    secret_name = "RDS-bhoomikadb"
    region_name = "ap-southeast-2"

    try:
        # Connect to AWS Secrets Manager
        client = boto3.client(
            service_name="secretsmanager",
            region_name=region_name
        )

        # Retrieve secret
        response = client.get_secret_value(
            SecretId=secret_name
        )

        # Convert JSON into Python dictionary
        secret = json.loads(response["SecretString"])

        # Display credentials in masked format
        print("========== DATABASE CREDENTIALS ==========")

        for key, value in secret.items():

            if any(word in key.lower()
                   for word in ["password", "pwd", "secret", "token"]):
                display_value = "********"
            else:
                display_value = "********"

            print(f"{key}: {display_value}")

        print("==========================================")
        print("Secret retrieved successfully!")

        # Return actual credentials for internal use
        return secret

    except ClientError:
        print("Error: Unable to retrieve secret from AWS.")
        raise

    except (ValueError, TypeError):
        print("Error: Secret is not valid JSON.")
        raise


# Execute function
credentials = get_secret()
