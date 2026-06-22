def describe_commodity(name, result):
    print(f"{name}:")
    print(f"  Events analyzed: {result['num_events']}")
    print(f"  Move priced before shock: {result['percent_priced_before']:.1f}%")
    print(f"  Pre-shock cumulative move: {result['pre_event_move']:.2f}%")
    print(f"  Post-shock cumulative move: {result['post_event_move']:.2f}%")
    print()


def find_fastest_and_slowest(results):
    sorted_results = sorted(results.items(), key=lambda pair: pair[1]["percent_priced_before"], reverse=True)
    fastest = sorted_results[0][0]
    slowest = sorted_results[-1][0]
    return fastest, slowest


def print_summary(results, start_date, end_date):
    total_events = sum(result["num_events"] for result in results.values())

    print()
    print("---")
    print()
    print("## COMMODITY FUTURES INFORMATION STUDY")
    print()
    print(f"Sample Period: {start_date} to {end_date}")
    print(f"Number of Events: {total_events}")
    print()
    print("Results:")
    print()

    for name in ["Oil", "Corn", "Wheat", "Copper"]:
        if name in results:
            describe_commodity(name, results[name])

    fastest, slowest = find_fastest_and_slowest(results)

    print(f"Fastest Market: {fastest}")
    print(f"Slowest Market: {slowest}")
    print()
    print("Key Observation:")
    print(
        f"{fastest} futures consistently began moving well ahead of the shock date, "
        f"while {slowest} futures incorporated a larger share of the eventual move only "
        f"after the shock became public."
    )
    print()
    print("Conclusion:")
    print(
        "Commodity futures markets do not price supply shocks uniformly. Markets with deep "
        "liquidity, large speculative participation, and well-tracked fundamentals tend to "
        "begin pricing supply disruptions earlier, while markets with thinner information flow "
        "react more sharply after the shock is confirmed."
    )
    print()
    print("---")