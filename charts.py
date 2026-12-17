import random
from api import getHistoricalPrices
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np


def getChart(rates):
    dates = []
    prices = []
    
    for inf in rates:
        dates.append(str(inf["effectiveDate"]))
        prices.append(round(float(inf["mid"]), 4))

    dates = np.array(dates)
    prices = np.array(prices, dtype=float)

    fig, ax = plt.subplots(figsize=(9, 5), facecolor="grey")
    ax.set_facecolor("grey")

    ax.plot(dates, prices, color="r", marker="o")

    ax.yaxis.set_major_locator(ticker.MaxNLocator(nbins=8))
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.4f PLN"))

    ax.margins(y=0.1)

    ax.set_xlabel("Data")
    ax.set_ylabel("Cena")

    ax.tick_params(axis="x", rotation=35)
    for label in ax.get_xticklabels():
        label.set_horizontalalignment("right")

    plt.tight_layout()

    file_name = f"{random.randint(100000000, 999999999)}.png"
    plt.savefig(file_name)
    plt.close(fig)
    return file_name


if __name__ == "__main__":
    file_name = getChart(getHistoricalPrices("eur", "05-10-2026"))