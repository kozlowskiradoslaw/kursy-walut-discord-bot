import matplotlib.pyplot as plt
import numpy as np
from api import getHistoricalPrices, getPrice

def getChart(rates):
    dates = []
    prices = []
    for inf in rates:
        dates.append(f"{inf['effectiveDate']}")
        prices.append(f"{inf['mid']} PLN")
    dates = np.array(dates)
    prices = np.array(prices)

    plt.figure(facecolor='grey')
    plt.plot(dates, prices, color='r', marker="o")
    plt.xlabel("Data")
    plt.ylabel("Cena")
    ax = plt.gca()
    ax.set_facecolor("grey")
    plt.show()

if __name__ == "__main__":
    getChart(getHistoricalPrices("eur", "05-12-2026"))