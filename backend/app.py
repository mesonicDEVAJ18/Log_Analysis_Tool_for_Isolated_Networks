from fastapi import FastAPI, Request
from analysis.ml_engine import detect_anomalies
from utils.logger import log_event
import json

app = FastAPI(title="Log Analysis Tool API")

@app.post("/ingest")
async def ingest_logs(request: Request):
    data = await request.body()
    log = json.loads(data)
    log_event(log)
    anomaly = detect_anomalies(log)
    if anomaly:
        return {"status": "alert", "message": "Suspicious activity detected!"}
    return {"status": "ok"}

@app.get("/health")
def health_check():
    return {"status": "running"}
