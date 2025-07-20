import matplotlib.pyplot as plt

def plot_sequence(sequence, title='Recurrence Relation Sequence', xlabel='Index (n)', ylabel='Value'):
    plt.figure(figsize=(10, 5))
    plt.plot(sequence, marker='o', linestyle='-', color='b')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid()
    plt.show()

def compare_exact_and_approximate(exact_sequence, approximate_sequence, title='Comparison of Exact and Approximate Solutions'):
    plt.figure(figsize=(10, 5))
    plt.plot(exact_sequence, marker='o', linestyle='-', color='g', label='Exact Solution')
    plt.plot(approximate_sequence, marker='x', linestyle='--', color='r', label='Approximate Solution')
    plt.title(title)
    plt.xlabel('Index (n)')
    plt.ylabel('Value')
    plt.legend()
    plt.grid()
    plt.show()


def visualize_sequence(sequence, title="Sequence Visualization", start_n=0):
    plt.figure(figsize=(6, 4))
    x_vals = list(range(start_n, start_n + len(sequence)))
    plt.plot(x_vals, sequence, marker='o')
    plt.title(title)
    plt.xlabel("n")
    plt.ylabel("Term Value")
    plt.grid(True)
    plt.show()