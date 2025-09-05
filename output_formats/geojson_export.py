import json

def export_geojson(detections, out_file="output/potholes.geojson"):
    features = []
    for det in detections:
        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [det["longitude"], det["latitude"]],
            },
            "properties": {k: v for k, v in det.items() if k not in ["latitude", "longitude"]}
        })
    geojson = {"type": "FeatureCollection", "features": features}
    with open(out_file, "w") as f:
        json.dump(geojson, f, indent=2)
