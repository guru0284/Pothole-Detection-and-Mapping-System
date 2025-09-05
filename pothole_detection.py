import os

def detect_potholes(image_path):
    return [
        {
            "id": f"{os.path.basename(image_path)}_1",
            "latitude": 12.950,
            "longitude": 79.145,
            "severity": "moderate",
            "detection_timestamp": "2025-09-04T09:00",
            "street_name": "gandhi road",
            "street_direction": "East",
            "image_url": image_path
        },
        {
            "id": f"{os.path.basename(image_path)}_2",
            "latitude": 12.995,
            "longitude": 79.145,
            "severity": "severe",
            "detection_timestamp": "2025-09-04T09:05",
            "street_name": "old katpadi road",
            "street_direction": "East",
            "image_url": image_path
        }
    ]
