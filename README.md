# Scalable AI Object Detection System 🧠 👁️

A high-performance microservice that utilizes **Deep Learning (YOLOv8)** to detect objects in images. Designed with an **Event-Driven Architecture** to decouple high-concurrency web requests from heavy AI inference tasks.

## 💡 The Problem & Solution
**The Problem:** Running complex AI models inside a standard web server (like Flask or FastAPI) blocks the main thread. If an image takes 2 seconds to process, the server freezes for everyone else.

**The Solution:** This system uses an **Asynchronous Task Queue** pattern:
1.  **Producer (FastAPI):** Accepts image uploads via REST API and pushes a job to the Redis Queue. Returns a Task ID instantly (<50ms latency).
2.  **Broker (Redis):** Acts as a high-speed buffer for incoming inference requests.
3.  **Consumer (Celery + YOLO):** A background worker picks up the job, loads the **YOLOv8 Neural Network**, processes the image, and saves the annotated result.



## 🛠️ Tech Stack
* **Backend Framework:** FastAPI (Python 3.10+)
* **Distributed Task Queue:** Celery
* **Message Broker:** Redis
* **Computer Vision:** YOLOv8 (Ultralytics), OpenCV, NumPy
* **Containerization:** Docker (for Redis infrastructure)

## 📂 Project Structure
```bash
├── ai_worker.py      # The "Brain": Loads YOLO model and processes images
├── main.py           # The "API": Handles HTTP requests and task submission
├── uploads/          # Stores uploaded and processed images
├── requirements.txt  # Python dependencies
└── README.md         # Documentation
🚀 How to Run Locally
1. Start Infrastructure (Redis)
We use Docker to run the Redis broker in an isolated container.

Bash

docker run -p 6379:6379 -d redis
2. Install Dependencies
Create a virtual environment and install the required packages.

Bash

pip install -r requirements.txt
3. Start the AI Worker (Consumer)
Open a terminal and start the Celery worker. This loads the Neural Network into memory.

Bash

# Windows
celery -A ai_worker.celery_app worker --pool=solo --loglevel=info

# Mac/Linux
celery -A ai_worker.celery_app worker --loglevel=info
4. Start the Web API (Producer)
Open a new terminal window and start the FastAPI server.

Bash

uvicorn main:app --reload
🧪 Usage & Testing
Open your browser to the automatic documentation:

👉 https://www.google.com/search?q=http://127.0.0.1:8000/docs

Expand the POST /analyze/ endpoint.

Click Try it out -> Choose File (Upload any image, e.g., a street scene).

Click Execute.

You will receive a task_id.

Check your uploads/ folder to see the generated image with bounding boxes drawn around detected objects!

📊 Example Output
Input: Raw image of a busy street.

Output: Annotated image with bounding boxes labeled "Person", "Car", "Bus", etc., plus a JSON summary of object counts.

Built by Sandeep PS


---
