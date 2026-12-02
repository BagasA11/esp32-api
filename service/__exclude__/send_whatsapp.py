from dotenv import load_dotenv
import os
from twilio.rest import Client
import json 

load_dotenv()

account_sid = os.environ["TWILIO_ACCOUNT_SID"]
account_number = os.environ['TWILIO_ACCOUNT_NUMBER']
auth_token = os.environ["TWILIO_AUTH_TOKEN"]
client = Client(account_sid, auth_token)

print(account_sid)
print(account_number)
print(auth_token)
print(client)

message = client.messages.create(
    from_=account_number,
    to="whatsapp:+6282112897283",
    content_sid="HXb5b62575e6e4ff6129ad7c8efe1f983e",
    content_variables=json.dumps({"1": "22 July 2026", "2": "3:15pm"}),
)

print(message.body)

