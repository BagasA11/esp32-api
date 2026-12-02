## Info
##### Project Name: Twillio-Flask REST API
##### Goal: To build webhook Twilio Whatsapp API
## Flow
```
user --[initialize conversation]--> twilio-whatsapp --[send webhook]--> flask --[sendback to]--> user
user --[command]--> twilio-whatsapp --[webhook request]--> flask --command_request--> iot
```
## Structure   