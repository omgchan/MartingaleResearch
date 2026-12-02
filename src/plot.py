import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def plot_equity(history):
    plt.figure(figsize=(10, 6))
    plt.plot(history)
    plt.title("Equity Curve")
    plt.xlabel("Trades")
    plt.ylabel("Balance")
    plt.show()


def plot_distribution(results):
    plt.figure(figsize=(10, 6))
    sns.histplot(results, kde=True)
    plt.title("Final Balance Distribution")
    plt.show()


def plot_base_wager_curve(C=1_000_000):
    n_values = np.arange(1, 25)
    b_values = C / (2**n_values - 1)

    plt.figure(figsize=(10, 6))
    plt.plot(n_values, b_values, marker='o')
    plt.yscale("log")
    plt.title("Base Wager vs Losing Streak")
    plt.show()