import os
from urllib import response
import requests
from time import sleep
TWITCH_ACCESS_TOKEN = os.environ.get('TWITCH_ACCESS_TOKEN')
TWITCH_CLIENT_ID = os.environ.get('TWITCH_CLIENT_ID')

def set_stream_title(title):
    headers = {
        'Client-ID': f'{TWITCH_CLIENT_ID}',
        'Authorization': f'Bearer {TWITCH_ACCESS_TOKEN}',
        'Content-Type': 'application/json'
    }
    data = {
        'title': title
    }

    response = requests.patch('https://api.twitch.tv/helix/channels?broadcaster_id=YOUR_CHANNEL_ID', headers=headers, json=data)
    if response.status_code == 204:
        print("Stream title updated successfully!")
    else:
        print(f"Failed to update title: {response.status_code} - {response.text}")

hours = 0
mins = 0
secs = 0
while True:
    secs += 15
    if secs >= 60:
        secs -= 60
        mins += 1
    if mins >= 60:
        mins = 0
        hours += 1
    set_stream_title(f'Waiting for {hours} hours {mins} minutes and {secs} seconds')
    sleep(15)