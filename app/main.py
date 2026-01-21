from fastapi import FastAPI


app = FastAPI(title="Aura API")
@app.get("/health")
async def health_check():
    return {"status": "ok"}