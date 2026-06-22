from data import download_prices, SHOCK_EVENTS, START_DATE, END_DATE
from analysis import run_full_analysis
from visuals import show_all_charts
from summary import print_summary


def main():
    print("Downloading commodity futures data...")
    price_data = download_prices()

    print("Running event study analysis...")
    results = run_full_analysis(price_data, SHOCK_EVENTS)

    print("Building research charts...")
    show_all_charts(results)

    print_summary(results, START_DATE, END_DATE)


if __name__ == "__main__":
    main()