import cv2
import cvlib as cv
from cvlib.object_detection import draw_bbox
import os

def detect_objects(frame):
    base_path = os.path.join(".cvlib", "object_detection", "yolo")
    config_path = os.path.join(base_path, "yolov4.cfg")
    weights_path = os.path.join(base_path, "yolov4.weights")
    labels_path = os.path.join(base_path, "coco.names")

    net = cv2.dnn.readNet(weights_path, config_path)
    with open(labels_path, "r") as f:
        labels = f.read().strip().split("\n")

    bbox, label, conf = cv.detect_common_objects(frame)
    frame_out = draw_bbox(frame, bbox, label, conf)
    return frame_out, label, conf
