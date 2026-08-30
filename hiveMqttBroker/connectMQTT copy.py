import paho.mqtt.client as mqtt

# HiveMQ Cloud settings
BROKER = "2522d5381c2948c9aa5815656951aa47.s1.eu.hivemq.cloud"
PORT = 8883

USERNAME = "hivemq.webclient.1779432756915"
PASSWORD = "v0$BR8X&:rgY!fA4L7aq"

TOPIC = "esp32/statusGPS"


# Called when connected
def on_connect(client, userdata, flags, rc):

    if rc == 0:
        print("Connected to HiveMQ!")

        # Subscribe topic
        client.subscribe(TOPIC)

    else:
        print("Connection failed:", rc)


# Called when message received
def on_message(client, userdata, msg):

    print("\nNew message received!")

    print("Topic:", msg.topic)

    payload = msg.payload.decode()

    print("Payload:", payload)


# Create client
client = mqtt.Client()

# Username/password
client.username_pw_set(USERNAME, PASSWORD)

# TLS/SSL
client.tls_set()

# Callback functions
client.on_connect = on_connect
client.on_message = on_message

# Connect broker
client.connect(BROKER, PORT)

# Infinite listening loop
client.loop_forever()