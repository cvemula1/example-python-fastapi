# Example Python FastAPI API

> ⚠️ **This repo contains intentional vulnerabilities and fake secrets for security scanner testing. DO NOT use in production.**

## Stack
- **Framework:** FastAPI 0.109.0
- **Python:** 3.12
- **Server:** Uvicorn

## Endpoints
| Method | Path | Response |
|--------|------|----------|
| GET | `/` | `{"message":"hello","framework":"FastAPI","version":"0.109.0","python":"3.12","greeting":"hi"}` |
| GET | `/health` | `{"status":"UP"}` |

## Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Docker
```bash
docker build -t example-python-fastapi .
docker run -p 8000:8000 example-python-fastapi
```

## Intentional Vulnerabilities
- requests 2.28.0 (CVEs)
- urllib3 1.26.5 (CVEs)
- cryptography 39.0.0 (multiple CVEs)
- Jinja2 3.1.2 (CVEs)
- PyYAML 5.4 (CVEs)
- Pillow 9.3.0 (multiple CVEs)
- paramiko 2.12.0 (CVEs)
- Unsafe eval() in /debug endpoint

## Intentional Secrets
- AWS credentials in source and .env
- OpenAI API key
- GitHub PAT
- Stripe secret key
- Database URL with password
