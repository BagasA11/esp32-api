from flask import jsonify, request, make_response, abort, url_for, render_template  # noqa; F401
# from flask import Blueprint
from service.common import status  # HTTP Status Codes
from . import app  # Import Flask application
# import requests
from service.models import Sensor 
from service.pubsub import get_pubsub, PubSubClient

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sensors', methods=['POST'])
def send_data():
    payload = request.get_json()
    sensor = Sensor()
    sensor.deserialize(payload)
    sensor.create()
    # publish data to mqtt
    pubsub_payload = sensor.to_str()
    pubsub_client = get_pubsub()
    pubsub_client.publish(PubSubClient.data_topic, pubsub_payload)
    return make_response({'id': sensor.id, 'tds':sensor.tds}, status.HTTP_201_CREATED)

@app.route('/sensors/<int:batch>')
def by_batch(batch:int):
    sensors = Sensor.get_by_batch(batch)
    data = [sensor if isinstance(sensor, dict) 
            else sensor.serialize() 
            for sensor in sensors]
    return jsonify(data), status.HTTP_200_OK

@app.get('/all')
def get_all():
    all = Sensor.all()
    data = [
        sensor if isinstance(sensor, dict) 
        else sensor.serialize()
        for sensor in all
    ]
    return jsonify(data[:70]), status.HTTP_200_OK

@app.route('/sensors/old_status', methods=['POST'])
def old_status():
    payload = request.args['args']
    client = get_pubsub()
    if payload.upper() == 'MULAI':
        client.publish(PubSubClient.status_topic, '1')
    elif payload.upper() == 'SELESAI':
        client.publish(PubSubClient.status_topic, '2')
    elif payload.upper() == 'RESET':
        reset_data = Sensor()
        data = reset_data.to_str()
        client.publish(PubSubClient.data_topic, data)
        client.publish(PubSubClient.status_topic, "0")
    return f"set status into {payload}", status.HTTP_200_OK

@app.route('/sensors/status/<int:batch>')
def set_status(batch):
    payload = request.args['args']
    client = get_pubsub()

    if payload.upper() == 'MULAI':
        client.publish(PubSubClient.status_topic, '1')
        return f"Status: MULAI untuk Batch {batch}.", status.HTTP_200_OK
    
    elif payload.upper() == 'SELESAI':
        last_data = Sensor.query.filter_by(batch=batch)\
                                .order_by(Sensor.id.desc())\
                                .first()
        menit_terakhir = 0
        tds_terakhir = 0
        
        if last_data:
            menit_terakhir = last_data.minute
            tds_terakhir = last_data.tds       
        # Kirim info status ke MQTT
        client.publish(PubSubClient.status_topic, '2')
        return f"Batch {batch} selesai pada menit ke-{menit_terakhir} dengan TDS {tds_terakhir}", status.HTTP_200_OK 
    
    elif payload.upper() == 'RESET':
        reset_data = Sensor()
        data = reset_data.to_str()
        client.publish(PubSubClient.data_topic, data)
        client.publish(PubSubClient.status_topic, "0")
        return f"Status: RESET untuk Batch {batch}.", status.HTTP_200_OK
    
    return "Invalid status", status.HTTP_400_BAD_REQUEST

@app.route('/sensors/mock_status')
def mock_status():
    param = request.args['args']
    app.logger.info(param)
    return f'sukses', status.HTTP_200_OK

app.route('/sensors/mock', methods=['POST'])
def mock_data():
    payload = request.get_json()
    app.logger.info(payload)
    client = get_pubsub()
    client.publish('mock', str(payload))
    return 'sukses', status.HTTP_200_OK
