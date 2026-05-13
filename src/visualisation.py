import matplotlib.pyplot as plt
import seaborn as sns

def plot_top_genres(genre_counts):

    plt.figure(figsize=(12,6))

    sns.barplot(
        x=genre_counts.values[:10],
        y=genre_counts.index[:10]
    )

    plt.title("Top 10 Genres")
    plt.show()