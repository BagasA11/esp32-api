"""
ENV Variable setup include:
- TWILIO_ACCOUNT_SID
- TWILIO_AUTH_TOKEN
- TWILIO_ACCOUNT_NUMBER
"""
import os


# client = Client(account_sid, auth_token)

__db_user=os.getenv('DATABASE_USER', 'root')
__db_passwd = os.getenv('DATABASE_PASSWORD')
__db_name = os.getenv('DATABASE_NAME')
__db_host = os.getenv('DATABASE_HOST', 'localhost')

DB_URI = f'mysql+pymysql://{__db_user}:{__db_passwd}@{__db_host}:3306/{__db_name}'
SQLALCHEMY_DATABASE_URI = DB_URI 

MQTT_BROKER=os.environ['MQTT_BROKER']