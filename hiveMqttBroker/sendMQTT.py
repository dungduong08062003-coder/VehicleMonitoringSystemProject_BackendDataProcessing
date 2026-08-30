import ssl
import paho.mqtt.client as mqtt
import os

from dotenv import load_dotenv



# Load .env file from the same directory as this script
env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')

load_dotenv(env_path, override=True)
BROKER = os.getenv("BROKER")
PORT = int(os.getenv("PORT"))

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")
TOPIC = os.getenv("TOPIC")


def publish_mqtt(topic, data):
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2
    )

    client.username_pw_set(USERNAME, PASSWORD)

    client.tls_set(
        tls_version=ssl.PROTOCOL_TLS_CLIENT
    )

    client.connect(BROKER, PORT, 60)
    client.loop_start()
    result = client.publish(
        topic,
        str(data),
        qos=1
    )
    result.wait_for_publish()

    print("published")

    client.loop_stop()

    client.disconnect()


def send(message):
    publish_mqtt("esp32/control", message)

send(1)

print("done")