import requests
import json
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv() 

topic = input('Enter the topic: ')

API_KEY = os.getenv('NEWS_API_KEY')

try:
    response = requests.get(f'https://newsdata.io/api/1/latest?apikey={API_KEY}&q={topic}&language=en&country=in', timeout=10)
    response.raise_for_status()
    data = response.json()

    
    if data['totalResults'] != 0:

        today_dateTime = datetime.now()

        formated_dateTime = str(today_dateTime.strftime('%d/%m/%Y - %I:%M:%S %p'))

        time = str(today_dateTime.time().strftime('%I:%M:%S %p'))
        date = str(today_dateTime.date())

        with open('news.json', 'w') as f:
            json.dump(data, f, indent=2)

        data_file = 'news_data.json'

        if os.path.exists(data_file) and os.path.getsize(data_file) > 0:
            with open(data_file, 'r', encoding='utf-8') as f:
                json_data = json.load(f)

        else:
            json_data = {}

        if date not in json_data:
            json_data[date] = {}

        if time not in json_data[date]:
            json_data[date][time] = []


        with open('news_insights.txt', 'a', encoding="utf-8") as paper:
            
            paper.write(f"--- Run Time: {formated_dateTime} ---\n")
            paper.write(f"--- Topic: {topic.title()} ---\n\n")

            for i in data['results']:
                title = i['title']
                description = i['description'] or "No description available!"  

                paper.write(f"Title: {title}\nDescription: {description}\n\n")

                json_data[date][time].append({
                    'title': title,
                    'description': description
                })
                    
        with open('news_data.json', 'w', encoding="utf-8") as f:
            json.dump(json_data, f, indent=2)

        print('News dumped successfully!')

    else:
        print('Invalid topic!')

    
except requests.RequestException:
    print("Failed to fetch news.")