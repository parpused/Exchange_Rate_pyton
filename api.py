import requests

def fetch_exchange_rate(base,target):
    API_KEY = "hycATeuB8ULmqJrJr1wY9PccNtS8TsCR"
    url = f"https://api.apilayer.com/exchangerates_data/latest?base=USD&symbols=PKR,EUR"
    headers = {"apikey": API_KEY}
    
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        # print(data)
        return{
        "base": data["base"],
        "target": data["rates"].keys(),
        "rates": data["rates"],
        "date": data["date"]
        }
    else:
        print("Error:", response.status_code, response.text)

# print(fetch_exchange_rate())