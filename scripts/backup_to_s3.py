"""
Simple demo backup script.

In a real setup this would:
- Run pg_dump against the RDS instance
- Save the dump to a local file
- Upload to S3 backup bucket

Here, we just show the structure and log what would happen.
"""

import os
from datetime import datetime

import boto3

BACKUP_BUCKET = os.getenv("BACKUP_BUCKET")
DB_ENDPOINT = os.getenv("DB_ENDPOINT")
DB_NAME = os.getenv("DB_NAME", "demo_db")

def main():
  if not BACKUP_BUCKET or not DB_ENDPOINT:
    print("Missing BACKUP_BUCKET or DB_ENDPOINT environment variables.")
    return

  timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
  object_key = f"backups/{DB_NAME}-{timestamp}.sql.gz"

  print(f"Simulating backup of {DB_NAME} from {DB_ENDPOINT} to s3://{BACKUP_BUCKET}/{object_key}")

  s3 = boto3.client("s3")
  s3.put_object(
      Bucket=BACKUP_BUCKET,
      Key=object_key,
      Body=b"Demo backup content (replace with real pg_dump output)"
  )

  print("Backup object created in S3 (demo).")

if __name__ == "__main__":
  main()
