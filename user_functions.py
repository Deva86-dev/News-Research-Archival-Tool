import os
import json

file_name = "news_data.json"

def search_news_date(date, month, year):
    if os.path.exists(file_name) and os.path.getsize(file_name) > 0:

        if len(str(date)) == 1:
            date = f"0{date}"

        if len(str(month)) == 1:
            month = f"0{month}"

        date_formate = f'{year}-{month}-{date}'

        with open(file_name) as f:
            data = json.load(f)
            

        if date_formate in data:  
            return {"result": data[date_formate], "date": date_formate, 'status_code': 200}
        else:
            return {'status_code': 400}
    else:
        return {'status_code': 404}
    
def search_news_time(option, date):
    option -= 1

    with open(file_name) as f:
            data = json.load(f)
            key = list(data[date].keys())
            value = key[option]
            
    return data[date][value]

def copy_to_newFile(date, content, name):
    with open(f'{name}_{date}.txt', 'a', encoding='utf=8') as f:
        for data in content:
            orig_data = f"\nTitle: {data['title']}\n\nDescription: {data['description']}\n"
            f.write(str(orig_data))
