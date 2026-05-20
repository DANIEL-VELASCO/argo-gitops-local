import os
from fastapi import FastAPI

app = FastAPI(title="API GitOps con Argo CD")

APP_NAME = os.getenv("APP_NAME", "api-gitops")
APP_MESSAGE = os.getenv("APP_MESSAGE", "Hola desde FastAPI")
APP_VERSION = os.getenv("APP_VERSION", "v1")


@app.get("/")
def home():
    return {
        "app": APP_NAME,
        "message": APP_MESSAGE,
        "version": APP_VERSION,
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }