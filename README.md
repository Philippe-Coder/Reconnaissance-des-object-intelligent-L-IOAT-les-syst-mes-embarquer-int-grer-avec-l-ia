# Reconnaissance d'Objets en Temps Réel avec YOLOv4 et MQTT

## Description du Projet

Ce projet est un système de **reconnaissance d'objets en temps réel** qui :

1. Capture un flux vidéo depuis une caméra IP (par exemple un smartphone utilisant IP Webcam).
2. Détecte les objets présents dans chaque image en utilisant le modèle **YOLOv4** via la bibliothèque **cvlib** et **OpenCV (DNN)**.
3. Affiche le résultat à l'écran avec les **bounding boxes** (cadres) et les labels des objets détectés.
4. Envoie les informations de détection (label + score de confiance) à un **broker MQTT** afin qu'elles puissent être consommées par d'autres systèmes (par exemple un ESP32, Node-RED, ou une application IoT).

Le projet est conçu pour s'intégrer à un environnement IoT où un microcontrôleur (ESP32) ou un orchestrateur (Node-RED) peut réagir aux objets détectés par l'IA.

---

## Architecture du Projet

```
reconnaissance_objets/
│
├── .cvlib/
│   └── object_detection/
│       └── yolo/
│           ├── yolov4.cfg          # Fichier de configuration YOLOv4
│           ├── yolov4.weights      # Poids du modèle YOLOv4 (~245 Mo)
│           └── coco.names          # Liste des 80 classes du dataset COCO
│
├── camera_stream.py                # Connexion au flux vidéo IP
├── object_detection.py             # Détection d'objets avec YOLOv4
├── mqtt_sender.py                  # Publication des résultats sur MQTT
├── generate_yolo_files.py          # Script utilitaire pour générer les fichiers YOLO
├── run.py                          # Point d'entrée principal du programme
├── requirements.txt                # Dépendances Python
└── README.md                       # Ce fichier
```

---

## Description des Modules

### `run.py` — Point d'entrée principal
- Initialise le flux vidéo via la fonction `get_stream(...)`.
- Lance une boucle infinie qui :
  - Lit une image (`frame`) du flux.
  - Appelle `detect_objects(frame)` pour détecter les objets.
  - Envoie les résultats via MQTT avec `send_objects(...)`.
  - Affiche la vidéo annotée à l'écran.
- Arrête le programme lorsque l'utilisateur appuie sur la touche **`q`**.

### `camera_stream.py` — Gestion du flux caméra
- Fonction `get_stream(url)` : ouvre le flux vidéo distant via OpenCV (`cv2.VideoCapture`).
- Lève une exception si le flux n'est pas accessible.

### `object_detection.py` — Détection IA
- Charge les fichiers YOLOv4 (`yolov4.cfg`, `yolov4.weights`, `coco.names`).
- Utilise la fonction `detect_common_objects(...)` de **cvlib** pour la détection.
- Renvoie l'image annotée (`frame_out`), la liste des labels et la liste des scores de confiance.

### `mqtt_sender.py` — Publication MQTT
- Se connecte à un broker MQTT (par défaut `localhost:1883`).
- Publie chaque objet détecté sur le topic **`esp32/ai`** sous la forme : `label: confiance`.

### `generate_yolo_files.py` — Utilitaire
- Script auxiliaire qui génère la structure de dossiers et des fichiers YOLO factices (placeholders).
- ⚠️ Ne remplace **pas** les vrais fichiers YOLOv4 qui doivent être téléchargés séparément.

---

## Prérequis

### Logiciels
- **Python 3.8+**
- **pip** (gestionnaire de paquets Python)
- Un **broker MQTT** (ex : [Mosquitto](https://mosquitto.org/)) installé localement ou accessible sur le réseau.
- Une application caméra IP (ex : [IP Webcam](https://play.google.com/store/apps/details?id=com.pas.webcam) sur Android) ou une webcam.

### Dépendances Python (`requirements.txt`)
```
opencv-python
cvlib
tensorflow
paho-mqtt
```

---

## Installation

### 1. Cloner le projet
```bash
git clone <url-du-repo>
cd reconnaissance_objets
```

### 2. Créer un environnement virtuel (recommandé)
```bash
python -m venv venv
# Sous Windows
venv\Scripts\activate
# Sous Linux / macOS
source venv/bin/activate
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Télécharger les fichiers YOLOv4
Les fichiers YOLOv4 doivent être placés dans le dossier `.cvlib/object_detection/yolo/` :

| Fichier | Lien de téléchargement |
|--------|--------------------------|
| `yolov4.cfg` | [yolov4.cfg](https://github.com/AlexeyAB/darknet/blob/master/cfg/yolov4.cfg) |
| `yolov4.weights` | [yolov4.weights](https://github.com/AlexeyAB/darknet/releases/download/darknet_yolo_v3_optimal/yolov4.weights) |
| `coco.names` | [coco.names](https://github.com/AlexeyAB/darknet/blob/master/data/coco.names) |

> 💡 Le fichier `yolov4.weights` fait environ **245 Mo**.

### 5. Installer et démarrer le broker MQTT
- Installer **Mosquitto** : https://mosquitto.org/download/
- Démarrer le service :
```bash
mosquitto -v
```

### 6. Configurer la caméra IP
- Installer **IP Webcam** sur smartphone.
- Démarrer le serveur, noter l'URL (ex : `http://172.16.9.93:8080/video`).
- Mettre à jour la variable `CAMERA_URL` dans [run.py](run.py#L6).

---

## Utilisation

### Lancer le programme
```bash
python run.py
```

### Comportement attendu
1. Une fenêtre OpenCV intitulée **"Détection Objets"** s'ouvre.
2. Le flux vidéo de la caméra IP s'affiche avec des **cadres colorés** autour des objets détectés (personne, voiture, chat, etc.).
3. Les détections sont publiées en continu sur le topic MQTT **`esp32/ai`**.
4. Appuyer sur **`q`** pour quitter.

### Exemple de messages MQTT publiés
```
esp32/ai → "person: 0.92"
esp32/ai → "dog: 0.78"
esp32/ai → "car: 0.85"
```

### Tester la réception MQTT (optionnel)
Dans un terminal séparé :
```bash
mosquitto_sub -h localhost -t esp32/ai
```

---

## Configuration

| Paramètre | Fichier | Valeur par défaut | Description |
|-----------|---------|--------------------|-------------|
| URL caméra | [run.py:6](run.py#L6) | `http://172.16.9.93:8080/video` | Adresse du flux vidéo |
| Broker MQTT | [mqtt_sender.py:4](mqtt_sender.py#L4) | `localhost:1883` | Adresse du broker MQTT |
| Topic MQTT | [mqtt_sender.py:9](mqtt_sender.py#L9) | `esp32/ai` | Topic de publication |

---

## Cas d'Usage

- **Domotique** : Allumer une lumière lorsqu'une personne est détectée.
- **Sécurité** : Envoyer une alerte lorsqu'un objet inattendu apparaît.
- **IoT** : Faire réagir un ESP32 (LED, buzzer, relais) selon les objets détectés.
- **Node-RED** : Créer des automatismes visuels basés sur les détections IA.

---

## Problèmes Connus / Limites

- Le programme charge le modèle YOLOv4 à **chaque appel** de `detect_objects` (dans [object_detection.py:12](object_detection.py#L12)), ce qui ralentit fortement la détection. Il est recommandé de charger le modèle **une seule fois** au démarrage.
- Aucune gestion d'erreur n'est mise en place si le broker MQTT est indisponible.
- Le flux vidéo peut se figer si la connexion réseau avec la caméra IP est mauvaise.
- Les performances dépendent de la puissance de la machine (CPU / GPU).

---

## Améliorations Possibles

- ✅ Charger le modèle YOLOv4 une seule fois (hors de la fonction `detect_objects`).
- ✅ Ajouter une gestion d'erreurs robuste pour MQTT et le flux vidéo.
- ✅ Permettre la configuration via un fichier `.env` ou `config.yaml`.
- ✅ Utiliser **YOLOv5/YOLOv8** pour de meilleures performances.
- ✅ Ajouter le **support GPU (CUDA)** pour accélérer la détection.
- ✅ Filtrer les objets envoyés à MQTT par seuil de confiance.

---

## Auteur

Projet développé dans le cadre d'une intégration IA + IoT.

## Licence

Libre pour usage éducatif et personnel.
