import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("localhost", 1883)  # ou IP de Node-RED

def send_objects(labels, confs):
    for label, conf in zip(labels, confs):
        msg = f"{label}: {round(conf, 2)}"
        client.publish("esp32/ai", msg)
