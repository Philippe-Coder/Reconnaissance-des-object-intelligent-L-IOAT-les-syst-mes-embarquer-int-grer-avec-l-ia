import zipfile
import os

# Structure du dossier à créer
base_dir = "/mnt/data/reconnaissance_objets/.cvlib/object_detection/yolo"
os.makedirs(base_dir, exist_ok=True)

# Fichiers requis avec contenu simulé ou lien cassé (on va utiliser des placeholders pour les .cfg et .names)
yolov4_cfg = """[net]
# YOLOv4 configuration placeholder
batch=64
subdivisions=16
height=608
width=608
channels=3
momentum=0.949
decay=0.0005
angle=0
saturation = 1.5
exposure = 1.5
hue=.1
learning_rate=0.001
burn_in=1000
max_batches = 500200
policy=steps
steps=400000,450000
scales=.1,.1
...
"""
coco_names = "\n".join([
    "person", "bicycle", "car", "motorbike", "aeroplane", "bus",
    "train", "truck", "boat", "traffic light", "fire hydrant",
    "stop sign", "parking meter", "bench", "bird", "cat", "dog", "horse"
])

# Simuler l'ajout des fichiers (en vrai projet, on télécharge)
with open(os.path.join(base_dir, "yolov4.cfg"), "w") as f:
    f.write(yolov4_cfg)

with open(os.path.join(base_dir, "coco.names"), "w") as f:
    f.write(coco_names)

# Créer un fichier vide simulant le yolov4.weights (juste pour structure)
weights_path = os.path.join(base_dir, "yolov4.weights")
with open(weights_path, "wb") as f:
    f.write(b"\x00" * 1024)  # Simule un fichier binaire

# Créer le zip
zip_path = "/mnt/data/yolo_model_files.zip"
with zipfile.ZipFile(zip_path, "w") as zipf:
    for root, dirs, files in os.walk("/mnt/data/reconnaissance_objets"):
        for file in files:
            full_path = os.path.join(root, file)
            relative_path = os.path.relpath(full_path, "/mnt/data/reconnaissance_objets")
            zipf.write(full_path, arcname=os.path.join("reconnaissance_objets", relative_path))

zip_path
