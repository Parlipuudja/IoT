import paho.mqtt.client as mqtt

# MQTT setup - use the actual host IP instead of service name/localhost
mqtt_server = '10.142.96.49'  # This is your actual MQTT broker IP
mqtt_port = 1883
client_id = 'rp_pi'
mqtt_user = 'ranno'
mqtt_password = 'rauakas1'
topic = 'test/topic'
valid_cards = {
    3103786876: '0001'
}

# Callback functions
def on_connect(client, userdata, flags, rc, properties=None):
    print("Connected with result code " + str(rc))
    client.subscribe(topic)

def on_message(client, userdata, msg):
    try:
        print(f"Message received: {msg.payload.decode()}")
        message = msg.payload.decode()
        if "CARD ID: " in message:
            card_id = int(message.split("CARD ID: ")[1])
            if card_id in valid_cards:
                print(f"Card ID {valid_cards[card_id]} is valid")
                client.publish(topic, f"Card ID {valid_cards[card_id]} is valid")
            else:
                print("Card ID is invalid")
                client.publish(topic, "Card ID is invalid")
    except Exception as e:
        print(f"Error processing message: {e}")
        print(f"Original message: {msg.payload.decode()}")

# Initialize the client (for paho-mqtt 2.0+)
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id)
client.username_pw_set(mqtt_user, mqtt_password)
client.on_connect = on_connect
client.on_message = on_message

# Connect to the broker
client.connect(mqtt_server, mqtt_port, 60)
client.loop_forever()