import paho.mqtt.client as mqtt
from config.settings import BROKER, PORT
from ingestion.mqtt_consumer import on_message

client = mqtt.Client()
client.on_message = on_message

client.connect(BROKER, PORT)
client.subscribe("fleet/obd/+/telemetry")

print("Trip Engine Running...")
client.loop_forever()
