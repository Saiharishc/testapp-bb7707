from fastapi import FastAPI

app = FastAPI(title="TestApp")

@app.get('/')
async def root():
    return {"message": "Hello World"}

@app.get('/items')
async def list_items():
    return []

@app.get('/test-data')
async def test_data():
    return {"data": "sample test data"}
