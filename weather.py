import json
import requests

def mete_zagruzka():
    with open("meteo_data.json", "r", encoding="utf-8") as f:
         data = json.load(f)
    return data

def meteo_slovar(mete):
    
    slov = {} 
    if "current" in mete:

        if "temperature_2m" in mete["current"]:
            
            slov["temperature_2m"] = mete["current"]["temperature_2m"]

        else:
            
            print("нет данных по температуре в последнем прогоне")

        if "time" in mete["current"]:
            
            slov["time"] = mete["current"]["time"]

        else:
            
            print("нет данных по времени в последнем прогоне")
    else:
        print("нету каких либо данных в прогоне")
    return slov



settings = {"latitude": "51.17", "longitude": "71.43","current": "temperature_2m","timezone": "auto"}


try:
        response = requests.get("https://api.open-meteo.com/v1/forecast", params=settings)

        
        if response.status_code == 200:
                data = response.json()

                with open("meteo_data.json", "w", encoding="utf-8") as f:
                     
                     json.dump(data, f, ensure_ascii=False, indent=2)

                print(f"данные за последний прогон: {meteo_slovar(data)}")

        else:
                try:
                       print(f"код ошибки {response.status_code}, последние данные: {meteo_slovar(mete_zagruzka())}")     
                except FileNotFoundError as g:
                       print(f"код ошибки {response.status_code}, последние данные отсутствуют")

except requests.exceptions.RequestException as o:

        try:
             print(f"данный адрес больше не действителен или временно недоступен, последние данные {meteo_slovar(mete_zagruzka())}, код ошибки {o}")
        
        except FileNotFoundError as p:
             print(f"данный адрес больше не действителен или временно недоступен, последние данные отсутствуют, код ошибки{p}")