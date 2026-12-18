import os
import requests
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException


TWILIO_ACC_SID = os.environ.get("TWILIO_ACC_SID")
TWILIO_ACC_AUTH_TKN = os.environ.get("TWILIO_AUTH_TKN")
API_KEY = os.environ.get("WEATHER_API_KEY")


account_sid = TWILIO_ACC_SID
client = Client(TWILIO_ACC_SID, TWILIO_ACC_AUTH_TKN)




params = {
    'lat' : 51.498241,
    'lon' : -0.423221,
    'appid' : API_KEY,
    'cnt': 4
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params = params)
response.raise_for_status()
result = response.json()
# print(result['main']['weather'])
umbrella = False
weather_id = []
for each_state in result['list']:
        if each_state['weather'][0]['id']:
            umbrella = True

if umbrella:
    print("Bring Umbrella")
    try:
        message = client.messages.create(
            body="sms_appointment_reminders",
            from_="whatsapp:+447723317807",
            to="whatsapp:+447344739643",
        )

    except TwilioRestException as e:
        print("HTTP:", e.status, "Code:", e.code, "URI:", e.uri)
        print("Details:", e.msg)

