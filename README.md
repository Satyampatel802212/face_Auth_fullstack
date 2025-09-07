# Face Auth Fullstack (Flask + MySQL + Frontend)

## Summary
Simple full-stack example: a Flask backend that receives webcam images (base64) from the browser,
computes face embeddings with `face_recognition`, stores embeddings in MySQL, and authenticates by distance.

## Setup (local)
1. Install MySQL and create a database, or use environment variables to point to a DB.
   ```sql
   CREATE DATABASE face_auth_db;
   ```
2. Set environment variables (or edit backend/db_config.py):
   - DB_HOST (default: localhost)
   - DB_USER (default: root)
   - DB_PASSWORD (default: your_password)
   - DB_NAME (default: face_auth_db)
3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize DB table:
   ```bash
   python backend/init_db.py
   ```
5. Run the app:
   ```bash
   python backend/app.py
   ```
6. Open browser at http://localhost:5000/

## Notes
- `face_recognition` requires `dlib`. If pip install fails, consider using conda or follow OS-specific build steps.
- This example is for educational/demo use only. For production, add authentication, HTTPS, encryption at rest, strong liveness checks, and rate-limiting.
