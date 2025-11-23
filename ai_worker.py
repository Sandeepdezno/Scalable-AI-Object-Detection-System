import cv2
from celery import Celery
from ultralytics import YOLO

# Initialize Celery app
celery_app = Celery("ai_factory", broker="redis://localhost:6379/0", backend="redis://localhost:6379/0")

# Load YOLO model
print("Loading YOLO model...")
model = YOLO("yolov8n.pt")

@celery_app.task(bind=True)
def detect_object_task(self, file_path):
    print(f"Processing file: {file_path}")

    try:
        #Run object detection
        results = model(file_path)
        result = results[0] # Get the first result

        #get the image
        img_array = result.plot(0) # Plot the first image with detections

        #save the result
        output_path = file_path.replace('.', '_detected.')
        cv2.imwrite(output_path, img_array)
        print(f"Detection completed. Output saved to: {output_path}")

        #Extract statistics
        stats = {}
        for box in result.boxes:
            class_id = int(box.cls[0])
            name = model.names[class_id]
            stats[name] = stats.get(name, 0) + 1
            
        return{
            "status": "Success",
            "processed_image": output_path,
            "objects_found": stats
        }
    except Exception as e:
        print(f"Error processing file {file_path}: {e}")
        return {
            "status": "Failed",
            "error": str(e)
        }