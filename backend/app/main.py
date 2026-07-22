from fastapi import FastAPI

app = FastAPI(
    title="KubeAccess Portal",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "application": "KubeAccess Portal",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
