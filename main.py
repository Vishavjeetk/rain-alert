import requests
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException

TWILIO_ACC_SID = "ACef20a0410d413bd223c451ba5f663539"
TWILIO_ACC_AUTH_TKN = "2c764b5eca6484c8a68e3fe44da5219d"


API_KEY = "9c9c7272a8ce1cd06abcebe7ad29b521"


api_key = "SKa3de3049342d817425f9894c5fbece9d"
api_secret = "kdrXTwB7Dh8LRwqrE9l4I42McJOfSJGj"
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

