import shutil
import os
from fastapi import FastAPI, File, UploadFile
from celery.result import AsyncResult
from ai_worker import detect_object_task, celery_app

app = FastAPI()
os.makedirs("uploads", exist_ok=True)

@app.post("/analyze/")
async def analyze_image(file: UploadFile = File(...)):
    # Save uploaded file
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Trigger Celery task
    task = detect_object_task.delay(file_location)
    
    return {"message": "Task submitted successfully", "task_id": task.id}

@app.get("/results/{task_id}")
async def get_results(task_id: str):
    task = AsyncResult(task_id)
    if task.state == "PENDING":
        return {"status": "Pending"}
    elif task.state == "FAILURE":
        return {"status": "Failed", "error": str(task.info)}
    else:
        return {"status": "Success", "result": task.result}