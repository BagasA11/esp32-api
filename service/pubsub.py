from gmqtt.mqtt.constants import MQTTv311
from gmqtt import Client as MQTTClient
import asyncio
from . import app

STOP = asyncio.Event()

def on_connect(client, flags, rc, properties):
    print('Connected')
    client.subscribe("command")

def on_disconnect(client, packet, exc=None):
    print('Disconnected')

def on_message(client, topic, payload, qos, properties):
    print('RECV MSG:', payload)

class PubSubClient:
    
    def __init__(self, broker=None):
        self.client = MQTTClient('clientid')
        self.client.on_connect = on_connect
        self.client.on_message = on_message
        self.client.on_disconnect = on_disconnect
        self.broker = broker

    def publish(self, topic, message):
        self.client.publish(topic, message)
    
    async def connect(self):
        await self.client.connect(self.broker, port=1883, keepalive=30, version=MQTTv311)
    
    # class property
    data_topic = 'logs'
    status_topic = 'status'

pubsub: PubSubClient | None = None

async def init_client(app):
    global pubsub
    pubsub = PubSubClient(app.config['MQTT_BROKER'])
    await pubsub.connect()
    await STOP.wait()
    
    
def get_pubsub() -> PubSubClient:
    global pubsub
    if pubsub is None:
        raise RuntimeError("PubSub belum diinisialisasi, panggil init_client(app) dulu")
    return pubsub
