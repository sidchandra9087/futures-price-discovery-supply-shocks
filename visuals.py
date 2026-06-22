import matplotlib.pyplot as plt
import numpy as np

COMMODITY_COLORS = {
    "Oil": "#2C3E50",
    "Corn": "#D4A017",
    "Wheat": "#8B6914",
    "Copper": "#B5651D",
}

COMMODITY_ORDER = ["Oil", "Corn", "Wheat", "Copper"]


def style_axis(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CCCCCC")
    ax.spines["bottom"].set_color("#CCCCCC")
    ax.tick_params(colors="#444444", labelsize=9)
    ax.grid(True, axis="y", color="#EAEAEA", linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)


def plot_average_response(ax, results):
    for name in COMMODITY_ORDER:
        if name not in results:
            continue
        path = results[name]["average_path"]
        ax.plot(
            path.index,
            path.values,
            label=name,
            color=COMMODITY_COLORS[name],
            linewidth=2,
        )

    ax.axvline(x=0, color="#999999", linewidth=1, linestyle="--", zorder=1)
    ax.set_title("Average Supply Shock Response", fontsize=12, fontweight="bold", loc="left")
    ax.set_xlabel("Days Relative to Shock", fontsize=10)
    ax.set_ylabel("Cumulative Return %", fontsize=10)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    style_axis(ax)


def plot_percent_priced_before(ax, results):
    names = [name for name in COMMODITY_ORDER if name in results]
    values = [results[name]["percent_priced_before"] for name in names]
    colors = [COMMODITY_COLORS[name] for name in names]

    bars = ax.bar(names, values, color=colors, width=0.55, zorder=3)

    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 1.5,
            f"{value:.0f}%",
            ha="center",
            fontsize=9,
            color="#333333",
        )

    ax.set_title("Percentage of Total Move Priced Before Event", fontsize=12, fontweight="bold", loc="left")
    ax.set_ylabel("Share of 180-Day Move (%)", fontsize=10)
    ax.axhline(y=0, color="#CCCCCC", linewidth=1)
    style_axis(ax)


def plot_speed_ranking(ax, results):
    ranked = sorted(
        [(name, results[name]["percent_priced_before"]) for name in COMMODITY_ORDER if name in results],
        key=lambda pair: pair[1],
        reverse=True,
    )

    names = [pair[0] for pair in ranked]
    values = [pair[1] for pair in ranked]
    colors = [COMMODITY_COLORS[name] for name in names]

    y_positions = np.arange(len(names))
    ax.barh(y_positions, values, color=colors, height=0.5, zorder=3)

    for y, value in zip(y_positions, values):
        ax.text(value + 1.5, y, f"{value:.0f}%", va="center", fontsize=9, color="#333333")

    ax.set_yticks(y_positions)
    ax.set_yticklabels(names, fontsize=10)
    ax.invert_yaxis()
    ax.set_title("Information Incorporation Speed Ranking", fontsize=12, fontweight="bold", loc="left")
    ax.set_xlabel("Share of Move Priced Before Shock (%)", fontsize=10)
    style_axis(ax)
    ax.grid(True, axis="x", color="#EAEAEA", linewidth=0.8, zorder=0)
    ax.grid(False, axis="y")


def plot_pre_vs_post(ax, results):
    names = [name for name in COMMODITY_ORDER if name in results]
    pre_values = [results[name]["pre_event_move"] for name in names]
    post_values = [results[name]["post_event_move"] for name in names]

    x_positions = np.arange(len(names))
    bar_width = 0.35

    ax.bar(
        x_positions - bar_width / 2,
        pre_values,
        width=bar_width,
        label="Before Shock",
        color="#4A6FA5",
        zorder=3,
    )
    ax.bar(
        x_positions + bar_width / 2,
        post_values,
        width=bar_width,
        label="After Shock",
        color="#C0392B",
        zorder=3,
    )

    ax.axhline(y=0, color="#CCCCCC", linewidth=1)
    ax.set_xticks(x_positions)
    ax.set_xticklabels(names, fontsize=10)
    ax.set_title("Pre-Shock vs Post-Shock Price Discovery", fontsize=12, fontweight="bold", loc="left")
    ax.set_ylabel("Cumulative Return %", fontsize=10)
    ax.legend(frameon=False, fontsize=9)
    style_axis(ax)


def build_research_figure(results):
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    fig.suptitle(
        "Price, Risk, and Structure in Commodity Futures\nHow Early Do Commodity Futures Markets Price Supply Shocks?",
        fontsize=14,
        fontweight="bold",
        y=0.98,
    )

    plot_average_response(axes[0, 0], results)
    plot_percent_priced_before(axes[0, 1], results)
    plot_speed_ranking(axes[1, 0], results)
    plot_pre_vs_post(axes[1, 1], results)

    fig.tight_layout(rect=[0, 0, 1, 0.93])
    return fig


def show_all_charts(results):
    build_research_figure(results)
    plt.show()