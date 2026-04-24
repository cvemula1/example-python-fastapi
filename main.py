import platform

from fastapi import FastAPI

app = FastAPI(title="Example FastAPI", version="1.0.0")

# FAKE SECRET - for testing secret scanners
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DATABASE_URL = "postgresql://admin:SuperSecret123!@db.example.com:5432/mydb"
OPENAI_API_KEY = "sk-proj-aBcDeFgHiJkLmNoPqRsTuVwXyZ0123456789abcdefghijklmno"
GITHUB_TOKEN = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdef12"


@app.get("/")
def hello():
    return {
        "message": "hello",
        "framework": "FastAPI",
        "version": "0.109.0",
        "python": platform.python_version(),
        "greeting": "hi",
    }


@app.get("/health")
def health():
    return {"status": "UP"}


# Intentionally unsafe: eval user input
@app.get("/debug")
def debug(expr: str = "1+1"):
    return {"result": eval(expr)}
