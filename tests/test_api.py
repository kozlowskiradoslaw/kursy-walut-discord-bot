import sys
import pytest
sys.path.append('../kursy-walut-discord-bot')
from api import getPrice, getHistoricalPrices, WrongCurrency, WrongDate
import requests
import json
import random
import validators as val

@pytest.fixture(scope="module")
def AVAILABLE_CURR():
    response = requests.get("https://api.nbp.pl/api/exchangerates/tables/a/?format=json")
    data = json.loads(response.content)

    AVAILABLE_CURR = []
    for ele in data[0]['rates']:
        AVAILABLE_CURR.append(ele['code'])
    yield AVAILABLE_CURR
    
def test_getPrice_proper_curr(AVAILABLE_CURR):
    for x in range(5):
        assert any([isinstance(getPrice(random.choice(AVAILABLE_CURR)), int), isinstance(getPrice(random.choice(AVAILABLE_CURR)), float)]), "Proper currencies doesn't work"
 
def test_getPrice_wrong_curr():
    with pytest.raises(WrongCurrency):
        for x in range(5):
            getPrice(random.randint(1111,9999)), "Wrong currencies marks as good"


def test_getHistoricalPrices_proper_date_range():
    tries = 0
    while tries<=5:
        start_date = f"{str(random.randint(1,30)).zfill(2)}-{str(random.randint(1,12)).zfill(2)}-{random.randint(2002, 2012)}"
        end_date = f"{random.randint(1,30)}-{random.randint(1,12)}-{random.randint(2013, 2026)}"
        if val.date_diff(start_date, end_date):
            tries+=1
            assert getHistoricalPrices('eur', start_date, end_date), "Proper date ranges doesn't work"

def test_getHistoricalPrices_wrong_date_range():
    tries = 0
    while tries<=5:
        end_date = f"{str(random.randint(1,30)).zfill(2)}-{str(random.randint(1,12)).zfill(2)}-{random.randint(2002, 2012)}"
        start_date = f"{random.randint(1,30)}-{random.randint(1,12)}-{random.randint(2013, 2026)}"
        with pytest.raises(WrongDate):
            tries+=1
            assert getHistoricalPrices('eur', start_date, end_date), "Wrong date ranges marks as good"

@pytest.mark.parametrize(
        "date", [
            ('sfgsa'),
            (f"{str(random.randint(-40,-1))}-{str(random.randint(1,12)).zfill(2)}-{random.randint(2002, 2012)}"),
            (f"{str(random.randint(-40,-1)).zfill(2)}-{str(random.randint(1,12))}-{random.randint(2002, 2026)}"),
            (f"{str(random.randint(-40,-1)).zfill(2)}{str(random.randint(1,12)).zfill(2)}{random.randint(2002, 2012)}"),
            (f"{str(random.randint(-40,-1)).zfill(2)}/{str(random.randint(1,12))}/{random.randint(2002, 2026)}")
        ]
)
def test_getHistoricalPrices_wrong_date_format(date):
    with pytest.raises(WrongDate):
        assert getHistoricalPrices('eur', date, date), "Wrong date format marks as good"

