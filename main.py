from fastapi import FastAPI


app = FastAPI()

@app.get("/")
async def main() -> dict:
    return {"message": "Hello from model-registry-api!"}