from fastapi import FastAPI

app = FastAPI(title="fastapi-service")


@app.get("/")
def root() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
