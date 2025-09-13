from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"status": "Todo api is running"}