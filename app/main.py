from fastapi import FastAPI

app = FastAPI(title="Minimal FastAPI App", version="0.1.0")


@app.get("/")
async def root():
    return {"status": "deployed"}
