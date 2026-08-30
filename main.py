import json
import time
import os
import paho.mqtt.client as mqtt
from dotenv import load_dotenv
from supabase import create_client, Client  # Use synchronous client
from warngingGmail import send_alert_email_help, send_email_OK
from services import device

# =====================================================
# CONFIGURATION & ENV
# =====================================================
load_dotenv()

# Use environment variables for security
BROKER = os.getenv("MQTT_BROKER", "7fef9acf63434b239249e62dd7c26ef5.s1.eu.hivemq.cloud")
PORT = int(os.getenv("MQTT_PORT", 8883))
USERNAME = os.getenv("MQTT_USER", "hivemq.webclient.1780018380192")
PASSWORD = os.getenv("MQTT_PASS", "J3rI,6F5AUk4?&@Ylucf")

# Initialize Supabase Sync Client
# Using Sync Client because Paho MQTT callbacks run in their own thread and aren't async-native
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

# =====================================================
# TOPICS & STATE
# =====================================================
TOPICS = [
    "esp32/statusGPS",
    "esp32/status",
    "esp32/ai",
    "esp32/dataGPS",
    "esp32/help",
    "esp32/ok"
]

DEVICE_ID = 6
last_message_time = time.time()
device_offline = False

# =====================================================
# MQTT CALLBACKS
# =====================================================
def on_connect(client, userdata, flags, rc):
    global device_offline
    if rc == 0:
        print("✅ Connected to HiveMQ!")
        for topic in TOPICS:
            client.subscribe(topic)
        
        # Mark device online
        device.UpdateDevice_status(device_id=DEVICE_ID, status_device="on")
        device_offline = False
    else:
        print(f"❌ Connection failed with code {rc}")

def on_message(client, userdata, msg):
    global last_message_time, device_offline

    last_message_time = time.time()
    try:
        payload = msg.payload.decode('utf-8')
    except UnicodeDecodeError:
        print(f"⚠️ [{msg.topic}]: Payload không phải UTF-8 — raw: {msg.payload.hex()}")
        return  # bỏ qua message này, không crash thread
    print(f"📩 [{msg.topic}]: {payload}")

    # 1. Update status to 'on' if it was offline
    if device_offline:
        device.UpdateDevice_status(device_id=DEVICE_ID, status_device="on")
        device_offline = False

    # 2. Route Logic based on Topic
    try:
        if msg.topic == "esp32/statusGPS":
            if payload == "NO_GPS":
                device.UpdateDevice_gps_off(device_id=DEVICE_ID)

        elif msg.topic == "esp32/dataGPS":
            gps_data = json.loads(payload)
            device.UpdateDevice_gps_on(
                device_id=DEVICE_ID, 
                gps_lat=gps_data.get("lat"), 
                gps_lon=gps_data.get("lon")
            )

        elif msg.topic == "esp32/status":
            device.UpdateDevice_status(device_id=DEVICE_ID, status_device=payload)

        elif msg.topic == "esp32/ai":
            device.UpdateDevice_ai_status(device_id=DEVICE_ID, status_device=payload)
        elif msg.topic == "esp32/ok":
            print("✅ Device OK received")
            response = supabase.table("device_data").select("*").eq("device_id", DEVICE_ID).execute()
            if response.data:
                record = response.data[0]
                send_email_OK(gmail=record.get("gmail"))

        elif msg.topic == "esp32/help":
            if payload == "help":
                # Fetch data synchronously
                response = supabase.table("device_data").select("*").eq("device_id", DEVICE_ID).execute()
                if response.data:
                    record = response.data[0]
                    send_alert_email_help(
                        lat=record.get("gps_lat"), 
                        lon=record.get("gps_lon"), 
                        gmail=record.get("gmail")
                    )
                    print(f"🚨 Help Alert Sent to {record.get('gmail')}")

    except Exception as e:
        print(f"⚠️ Error processing message: {e}")

# =====================================================
# MONITORING LOOP
# =====================================================
def check_device_timeout():
    global device_offline
    current_time = time.time()

    # If no message for 60 seconds and currently marked online
    if (current_time - last_message_time > 60) and not device_offline:
        print("\n🕒 DEVICE TIMEOUT - Setting Offline")
        try:
            device.UpdateDevice_status(device_id=DEVICE_ID, status_device="off")
            device_offline = True
        except Exception as e:
            print(f"Error updating offline status: {e}")

def run_mqtt():
    client = mqtt.Client()
    client.username_pw_set(USERNAME, PASSWORD)
    client.tls_set() # Enable TLS for HiveMQ Cloud
    
    client.on_connect = on_connect
    client.on_message = on_message

    print("Connecting to Broker...")
    client.connect(BROKER, PORT)

    # Start the network loop in a separate thread
    client.loop_start()

    try:
        while True:
            check_device_timeout()
            time.sleep(5)
    except KeyboardInterrupt:
        print("Stopping...")
        client.disconnect()
        client.loop_stop()

if __name__ == "__main__":
    run_mqtt()