import requests
import json
import datetime
import validators as val
class WrongCurrency(Exception):
    pass

class WrongDate(Exception):
    pass

def getPrice(currency):
    response = requests.get(f'https://api.nbp.pl/api/exchangerates/rates/a/{currency}/?format=json')
    if response.status_code != 200:
        raise WrongCurrency
    json_content = json.loads(response.content)
    price = json_content["rates"][0]["mid"]
    return price

def getHistoricalPrices(currency, start_date, end_date=datetime.datetime.now().date().strftime("%d-%m-%Y")):   #data_range format:   dd-mm-yyyy
    if not val.date_format(start_date) or not val.date_format(end_date):
        raise WrongDate(f"start_date: {start_date}, end_date: {end_date}")
    
    start_date_list = start_date.split("-")
    start_date_formatted = f"{start_date_list[2]}-{start_date_list[1]}-{start_date_list[0]}"

    end_date_list = end_date.split("-")
    end_date_formatted = f"{end_date_list[2]}-{end_date_list[1]}-{str(int(end_date_list[0])).zfill(2)}"
    print(end_date_formatted)
        
    response = requests.get(f'https://api.nbp.pl/api/exchangerates/rates/a/{currency}/{start_date_formatted}/{end_date_formatted}/?format=json')
    if response.status_code != 200:
        raise WrongCurrency(f"Currency: {currency}")
    
    json_content = json.loads(response.content)
    rates = json_content['rates']
    return rates

if __name__ == "__main__":
    print(getHistoricalPrices("gbp", "14-12-2026", "15-12-2026"))