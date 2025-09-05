from data_acquisition import load_images
from pothole_detection import detect_potholes
from output_formats.geojson_export import export_geojson
from output_formats.heatmap_export import export_heatmap

if __name__ == "__main__":
    images = load_images("input_data")
    all_detections = []
    for img in images:
        detections = detect_potholes(img)
        all_detections.extend(detections)
    
    export_geojson(all_detections, "output/potholes.geojson")
    export_heatmap("output/heatmap.txt")
    print("Pipeline complete. Outputs saved in 'output/' folder.")
