# main-test

Minimal FastAPI web application.

## Endpoints
- `GET /`: returns `{"status": "deployed"}`

## Local Development

Install dependencies and run tests:
```bash
pip install -r requirements.txt
pytest
```

Run the local server:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Docker

Build and run the container:
```bash
docker build -t fastapi-app .
docker run -p 8080:8080 fastapi-app
```
