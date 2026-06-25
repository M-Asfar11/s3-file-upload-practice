import boto3
from botocore.exceptions import ClientError

bucket_name = 'myde-bootcamp-staging'
file_name = 'sample.txt'

try:
    s3_client = boto3.client('s3')

    s3_client.upload_file(
        file_name, 
        bucket_name, 
        file_name
    )

    print(f"File '{file_name}' uploaded successfully.")

except FileNotFoundError:
    print("Local file not found")

except ClientError as e:
    print("Aws error:")
    print(e)

except Exception as e:
    print("Unexpected error:")
    print(e)
