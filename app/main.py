from fastapi import FastAPI
from app.routes import matching, semantic

app = FastAPI(title="Deel Transaction Matching API")

app.include_router(matching.router, prefix="/api/v1", tags=["matching"])
app.include_router(semantic.router, prefix="/api/v1", tags=["semantic"])

@app.get("/")
def health_check():
    return {"status": "healthy"}
