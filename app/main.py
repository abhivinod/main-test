from fastapi import FastAPI

app = FastAPI(title="Minimal FastAPI App")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"status": "deployed"}
