from fastapi import FastAPI

app = FastAPI()

# 示例数据（模拟GPS坐标）
gps_data = [
    {"lat": 11.11, "lon": 11.22},
    {"lat": 22.11, "lon": 22.22},
    {"lat": 33.11, "lon": 33.22}
]

@app.get("/")
def root():
    return {"message": "GPS API is running"}

@app.get("/gps")
def get_gps():
    return {"gps": gps_data}
