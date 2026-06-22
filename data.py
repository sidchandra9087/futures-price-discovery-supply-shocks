import pandas as pd
import yfinance as yf

TICKERS = {
    "Oil": "CL=F",
    "Corn": "ZC=F",
    "Wheat": "ZW=F",
    "Copper": "HG=F",
}

START_DATE = "2008-01-01"
END_DATE = "2024-12-31"

SHOCK_EVENTS = {
    "Oil": [
        {"date": "2014-11-27", "label": "OPEC refuses to cut output"},
        {"date": "2016-11-30", "label": "OPEC agrees to first cut since 2008"},
        {"date": "2020-03-08", "label": "Saudi-Russia price war begins"},
        {"date": "2020-04-12", "label": "OPEC+ record 9.7 mbd cut agreed"},
        {"date": "2022-10-05", "label": "OPEC+ 2 mbd production cut"},
        {"date": "2023-04-02", "label": "OPEC+ surprise voluntary cuts"},
        {"date": "2023-11-30", "label": "OPEC+ extends voluntary cuts into 2024"},
    ],
    "Corn": [
        {"date": "2012-06-15", "label": "2012 Midwest drought intensifies"},
        {"date": "2012-07-11", "label": "USDA slashes corn yield forecast"},
        {"date": "2011-06-01", "label": "2011 spring planting delays"},
        {"date": "2019-06-01", "label": "2019 record planting delays"},
    ],
    "Wheat": [
        {"date": "2010-08-05", "label": "Russia announces wheat export ban"},
        {"date": "2012-07-01", "label": "2012 Russia and Black Sea drought"},
        {"date": "2022-02-24", "label": "Russia invades Ukraine"},
        {"date": "2023-07-17", "label": "Russia exits Black Sea grain deal"},
    ],
    "Copper": [
        {"date": "2014-01-13", "label": "Indonesia raw ore export ban"},
        {"date": "2017-02-09", "label": "Escondida mine workers strike"},
        {"date": "2019-10-21", "label": "Chile social unrest disrupts mining"},
        {"date": "2022-12-08", "label": "Las Bambas mine blockade halts output"},
    ],
}


def download_prices():
    all_prices = {}
    for name, ticker in TICKERS.items():
        raw = yf.download(ticker, start=START_DATE, end=END_DATE, progress=False)
        if raw.empty:
            continue
        close_prices = raw["Close"]
        if isinstance(close_prices, pd.DataFrame):
            close_prices = close_prices.iloc[:, 0]
        all_prices[name] = close_prices.dropna()
    return all_prices


def get_event_list(commodity_name):
    return SHOCK_EVENTS[commodity_name]