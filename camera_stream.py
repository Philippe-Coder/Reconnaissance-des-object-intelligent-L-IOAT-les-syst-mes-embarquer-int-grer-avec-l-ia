import cv2

def get_stream(url):
    cap = cv2.VideoCapture(url)
    if not cap.isOpened():
        raise Exception("Impossible d'ouvrir le flux vidéo")
    return cap
