# Object Storage Task - MinIO

## Overview
This project demonstrates basic operations with **MinIO** (S3-compatible object storage), including creating, listing, reading, updating, and deleting objects.  
It also answers theoretical questions about S3, buckets, folders, and versioning.

## Setup

1. **Install Docker** if you haven't already.
2. **Run MinIO container**:
```bash
docker run -p 9000:9000 -p 9001:9001 --name minio -e MINIO_ROOT_USER=minioadmin -e MINIO_ROOT_PASSWORD=minioadmin minio/minio server /data --console-address ":9001"
"# Task4" 
