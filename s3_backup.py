import boto3
import os

# S3 resource create karo
s3 = boto3.resource('s3', region_name='us-east-2')

# Bucket ka naam aur file ka path
bucket_name = 'bani-bucket-3737'
file_path = '/home/bani/Python/Backups.py/backup_2025-09-11.tar.gz'
key_name = os.path.basename(file_path)  # S3 me file ka naam

def create_bucket_if_not_exists(s3, bucket_name):
    bucket = s3.Bucket(bucket_name)
    if bucket.creation_date is None:  # agar bucket nahi hai to create karo
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={'LocationConstraint': 'us-east-2'}
        )
        print(f"Bucket '{bucket_name}' created!")
    else:
        print(f"Bucket '{bucket_name}' already exists!")

def upload_file_to_s3(s3, bucket_name, file_path, key_name):
    print(f"Uploading {file_path} to S3 bucket {bucket_name}...")
    s3.Bucket(bucket_name).upload_file(file_path, key_name)
    print("File uploaded successfully!")

# Pehle bucket check karo, agar nahi hai to create karo
create_bucket_if_not_exists(s3, bucket_name)

# Ab file upload karo
upload_file_to_s3(s3, bucket_name, file_path, key_name)
