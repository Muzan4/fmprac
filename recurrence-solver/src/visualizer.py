import matplotlib.pyplot as plt
import mplcyberpunk
import random

# List of colors to choose from
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k']

def plot_sequence(sequence, title='Recurrence Relation Sequence', xlabel='Index (n)', ylabel='Value'):
    plt.style.use('cyberpunk')
    plt.figure(figsize=(10, 5))
    color = random.choice(colors)
    plt.plot(sequence, marker='o', linestyle='-', color=color)
    mplcyberpunk.add_glow_effects()
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid()
    plt.show()

def compare_exact_and_approximate(exact_sequence, approximate_sequence, title='Comparison of Exact and Approximate Solutions'):
    plt.style.use('cyberpunk')
    plt.figure(figsize=(10, 5))
    color1, color2 = random.sample(colors, 2)
    plt.plot(exact_sequence, marker='o', linestyle='-', color=color1, label='Exact Solution')
    plt.plot(approximate_sequence, marker='x', linestyle='--', color=color2, label='Approximate Solution')
    mplcyberpunk.add_glow_effects()
    plt.title(title)
    plt.xlabel('Index (n)')
    plt.ylabel('Value')
    plt.legend()
    plt.grid()
    plt.show()


def visualize_sequence(sequence, title="Sequence Visualization"):
    plt.style.use('cyberpunk')
    plt.figure(figsize=(6, 4))
    color = random.choice(colors)
    plt.plot(range(len(sequence)), sequence, marker='o', color=color)
    mplcyberpunk.add_glow_effects()
    plt.title(title)
    plt.xlabel("n")
    plt.ylabel("Term Value")
    plt.grid(True)
    plt.show()
