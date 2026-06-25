# from ultralytics import YOLO
# import cv2

# # Load model
# model = YOLO("yolov5s.pt")

# # Load image
# image = cv2.imread("images/test.jpg")

# # Run detection
# results = model(image)

# # Show results
# annotated_frame = results[0].plot()

# cv2.imshow("Detection", annotated_frame)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

from ultralytics import YOLO
import cv2
import numpy as np

# Load YOLO model
model = YOLO("yolov5s.pt")

# Load image
image = cv2.imread("images/test.jpg")

# Run detection
results = model(image)

# Calculate Average Confidence
boxes = results[0].boxes

if boxes is not None and len(boxes) > 0:
    avg_confidence = np.mean(
        boxes.conf.cpu().numpy()
    ) * 100

    print(
        f"Average Confidence: {avg_confidence:.2f}%"
    )
else:
    print("No objects detected")

# Draw detections
annotated_frame = results[0].plot()

# Display image
cv2.imshow(
    "YOLOv5 Object Detection",
    annotated_frame
)

cv2.waitKey(0)
cv2.destroyAllWindows()