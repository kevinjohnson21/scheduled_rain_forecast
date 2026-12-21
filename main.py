import requests
import smtplib
import os

API_KEY = os.environ.get("OWM_API_KEY")
MY_LAT = os.environ.get("MY_LAT")
MY_LONG = os.environ.get("MY_LONG")
my_email = os.environ.get("MY_EMAIL_ADDRESS")
password = os.environ.get("EMAIL_APP_PW")

def send_email(to_addrs):
    with smtplib.SMTP('smtp.gmail.com', 587) as connection:
        connection.starttls()
        connection.login(my_email, password)
        connection.sendmail(
            from_addr='my_email',
            to_addrs=f'{to_addrs}',
            msg='Subject: Rain Alert!\n\n'
                'Bring your umbrella')

weather_parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": API_KEY,
    "cnt": 4,
}

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"

response = requests.get(url=OWM_Endpoint, params=weather_parameters)
response.raise_for_status()
data = response.json()

will_rain = False
for forcast in data["list"]:
    weather_id_code = forcast["weather"][0]["id"]
    if int(weather_id_code) < 700:
        will_rain = True
if will_rain:
    send_email(to_addrs=my_email)








