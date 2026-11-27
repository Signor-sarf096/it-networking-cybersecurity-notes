from fastapi import FastAPI

app = FastAPI(title="Learning Lab", version="1.0.0")


@app.get("/")
def home() -> dict[str, str]:
    return {"message": "Hello from a local FastAPI learning lab."}
