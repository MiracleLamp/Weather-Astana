import requests
import json

def mete_zagruzka(name):
    with open(name, "r", encoding="utf-8") as f:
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


def meteo_func(latitude, longitude, name):



    settings = {"latitude": latitude, "longitude": longitude,"current": "temperature_2m","timezone": "auto"}

    try:
        response = requests.get("https://api.open-meteo.com/v1/forecast", params=settings)

        
        if response.status_code == 200:
                data = response.json()
                
                with open(name, "w", encoding="utf-8") as f:
                     
                     json.dump(data, f, ensure_ascii=False, indent=2)

                return meteo_slovar(data)

        else:
                try:
                      return meteo_slovar(mete_zagruzka(name))
                except FileNotFoundError as g:
                      return print(f"код ошибки {response.status_code}, последние данные отсутствуют")

    except requests.exceptions.RequestException as o:

        try:    
             return meteo_slovar(mete_zagruzka(name))
        
        except FileNotFoundError as p:
             return print(f"данный адрес больше не действителен или временно недоступен, последние данные отсутствуют, код ошибки{p}")


a = { "city1": {
       "name": "kokshetau",
       "name.json": "kokshetau.json",
       "latitude": 53.17,
       "longitude": 69.23
    },
    "city2": {
        "name": "stepnogorsk",
        "name.json": "stepnogorsk.json",
        "latitude": 52.35,
        "longitude": 71.88
    },
    "city3": {
        "name": "atbasar",
        "name.json": "atbasar.json",
        "latitude": 51.82,
        "longitude": 68.36
        }
}

for i in a:
    print(a[i]["name"], meteo_func(a[i]["latitude"], a[i]["longitude"], a[i]["name.json"]))
    