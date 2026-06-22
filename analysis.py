import pandas as pd
import numpy as np

WINDOW_BEFORE = 180
WINDOW_AFTER = 30
SNAPSHOT_DAYS = [-180, -120, -90, -60, -30, 0, 30]


def find_closest_index(price_series, target_date):
    target = pd.Timestamp(target_date)
    position = price_series.index.searchsorted(target)
    if position >= len(price_series):
        position = len(price_series) - 1
    return position


def build_event_path(price_series, event_date):
    center = find_closest_index(price_series, event_date)

    start = center - WINDOW_BEFORE
    end = center + WINDOW_AFTER

    if start < 0 or end >= len(price_series):
        return None

    window_prices = price_series.iloc[start:end + 1]
    base_price = window_prices.iloc[0]

    relative_days = list(range(-WINDOW_BEFORE, WINDOW_AFTER + 1))
    cumulative_return = (window_prices.values / base_price - 1.0) * 100

    return pd.Series(data=cumulative_return, index=relative_days)


def build_all_event_paths(price_series, events):
    paths = []
    for event in events:
        path = build_event_path(price_series, event["date"])
        if path is not None:
            paths.append(path)
    return paths


def average_event_paths(paths):
    if len(paths) == 0:
        return None
    combined = pd.concat(paths, axis=1)
    return combined.mean(axis=1)


def get_snapshot_values(average_path):
    snapshot = {}
    for day in SNAPSHOT_DAYS:
        snapshot[day] = average_path.loc[day]
    return snapshot


def percent_priced_before_event(average_path):
    start_value = average_path.loc[-WINDOW_BEFORE]
    event_value = average_path.loc[0]
    end_value = average_path.loc[WINDOW_AFTER]

    total_move = end_value - start_value
    pre_event_move = event_value - start_value

    if abs(total_move) < 1.0:
        return 0.0

    percent_before = (pre_event_move / total_move) * 100
    percent_before = max(min(percent_before, 100.0), 0.0)
    return percent_before


def pre_and_post_moves(average_path):
    start_value = average_path.loc[-WINDOW_BEFORE]
    event_value = average_path.loc[0]
    end_value = average_path.loc[WINDOW_AFTER]

    pre_move = event_value - start_value
    post_move = end_value - event_value

    return pre_move, post_move


def run_full_analysis(price_data, shock_events):
    results = {}

    for commodity_name, price_series in price_data.items():
        events = shock_events[commodity_name]
        paths = build_all_event_paths(price_series, events)
        average_path = average_event_paths(paths)

        if average_path is None:
            continue

        percent_before = percent_priced_before_event(average_path)
        pre_move, post_move = pre_and_post_moves(average_path)

        results[commodity_name] = {
            "average_path": average_path,
            "num_events": len(paths),
            "percent_priced_before": percent_before,
            "pre_event_move": pre_move,
            "post_event_move": post_move,
        }

    return results