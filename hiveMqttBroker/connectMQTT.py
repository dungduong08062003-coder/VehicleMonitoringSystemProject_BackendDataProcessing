import json
import paho.mqtt.client as mqtt
import services.device

# =====================================================
# HIVEMQ CLOUD
# =====================================================
BROKER = "7fef9acf63434b239249e62dd7c26ef5.s1.eu.hivemq.cloud"

PORT = 8883

USERNAME = "hivemq.webclient.1780018380192"

PASSWORD = "J3rI,6F5AUk4?&@Ylucf"

# =====================================================
# TOPICS
# =====================================================
TOPIC1 = "esp32/statusGPS"

TOPIC2 = "esp32/status"

TOPIC3 = "esp32/ai"

TOPIC4 = "esp32/dataGPS"


# =====================================================
# GLOBAL STATE
# =====================================================
is_connected = False

# =====================================================
# MQTT CONNECT
# =====================================================
def on_connect(client, userdata, flags, rc):

    global is_connected

    if rc == 0:

        print("Connected to HiveMQ!")

        is_connected = True

        # subscribe all topics
        client.subscribe(TOPIC1)

        client.subscribe(TOPIC2)

        client.subscribe(TOPIC3)

        client.subscribe(TOPIC4)



    else:

        print("Connection failed:", rc)

        is_connected = False

        services.device.UpdateDevice_status(
            device_id=6,
            status="offline"
        )

# =====================================================
# MQTT MESSAGE
# =====================================================
def on_message(client, userdata, msg):

    print("\n===== NEW MESSAGE =====")

    print("Topic:", msg.topic)

    payload = msg.payload.decode()

    print("Payload:", payload)

    # =================================================
    # GPS STATUS
    # =================================================
    if msg.topic == TOPIC1:

        if payload == "NO_GPS":

            services.device.UpdateDevice_gps_off(
                device_id=6
            )

        elif payload == "ON_GPS":

            services.device.UpdateDevice_gps_status(
                device_id=6,
                status_device="ON_GPS"
            )

    # =================================================
    # GPS DATA
    # =================================================
    elif msg.topic == TOPIC4:

        try:

            gps_data = json.loads(payload)

            lat = gps_data["lat"]

            lon = gps_data["lon"]

            sat = gps_data["sat"]

            alt = gps_data["alt"]

            print("LAT:", lat)

            print("LON:", lon)

            print("SAT:", sat)

            print("ALT:", alt)

            services.device.UpdateDevice_gps_on(
                device_id=6,
                gps_lat=lat,
                gps_lon=lon
            )

        except Exception as e:

            print("GPS JSON ERROR:", e)

    # =================================================
    # DEVICE STATUS
    # =================================================
    elif msg.topic == TOPIC2:

        services.device.UpdateDevice_status(
            device_id=6,
            status=payload
        )

    # =================================================
    # AI RESULT
    # =================================================
    elif msg.topic == TOPIC3:

        services.device.UpdateDevice_ai_status(
            device_id=6,
            status_ai=payload
        )



# =====================================================
# MAIN MQTT LOOP
# =====================================================
def handle_mqtt_and_database():

    # create client
    client = mqtt.Client()

    # username/password
    client.username_pw_set(
        USERNAME,
        PASSWORD
    )

    # TLS SSL
    client.tls_set()

    # callbacks
    client.on_connect = on_connect

    client.on_message = on_message

    # connect broker
    client.connect(
        BROKER,
        PORT
    )

    # infinite loop
    client.loop_forever()

# =====================================================
# START
# =====================================================
handle_mqtt_and_database()