from fastapi import FastAPI
from solver import solve_shift
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Shift Optimizer API"}

@app.get("/generate-shift")
def generate_shift():
    # 最適化ロジックを呼び出し
    data = solve_shift()
    return {"status": "success", "data": data}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)