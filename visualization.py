import matplotlib.pyplot as plt
from pathlib import Path

def save_figure(fig, path):
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)

def plot_histogram(df, output_dir: Path):
    fig, ax = plt.subplots()
    ax.hist(df["Overall"], bins=5)
    ax.set_xlabel("Overall Rating")
    ax.set_ylabel("Number of Students")
    ax.set_title("Overall Rating Distribution")

    path = output_dir / "histogram.png"
    save_figure(fig, path)
    return str(path)

def plot_pie_chart(df, output_dir: Path):
    counts = df["Overall"].value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Overall Rating Percentage")

    path = output_dir / "pie_chart.png"
    save_figure(fig, path)
    return str(path)

def plot_bar_chart(df, output_dir: Path):
    avg_scores = df[["Teaching", "Content", "Interaction", "Overall"]].mean()
    fig, ax = plt.subplots()
    ax.bar(avg_scores.index, avg_scores.values)
    ax.set_ylim(0, 5)
    ax.set_ylabel("Average Score")
    ax.set_title("Average Feedback Scores")

    path = output_dir / "bar_chart.png"
    save_figure(fig, path)
    return str(path)
