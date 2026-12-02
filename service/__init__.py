import sys
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
load_dotenv()
# import logging
import threading, asyncio
# from service.common import log_handlers

# pylint: disable=wrong-import-position
from service import config
app = Flask(__name__, static_folder='static')
app.config.from_object(config)
cors = CORS(app)

from service.pubsub import pubsub, init_client
def start_mqtt(app):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(init_client(app))

threading.Thread(target=start_mqtt, args=(app,), daemon=True).start()

from service import routes# noqa: F401 E402


# pylint: disable=wrong-import-position
from service.common import cli_command, log_handlers, error_handlers  # noqa: F401 E402
log_handlers.init_logging(app, 'gunicorn.error')

if __name__ == '__main__':
    from service import models
    models.init_db(app)
    

    # Import the routes After the Flask app is created
    # pylint: disable=wrong-import-position, cyclic-import, wrong-import-order

    app.run(debug=True)