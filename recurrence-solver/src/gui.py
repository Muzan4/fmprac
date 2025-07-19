from tkinter import Tk, Label, Entry, Button, Text, END
from recurrence import compute_recurrence, solve_recurrence
from visualizer import visualize_sequence

class RecurrenceSolverGUI:
    def __init__(self, master):
        self.master = master
        master.title("Recurrence Relation Solver and Visualizer")

        self.label = Label(master, text="Enter Recurrence Relation (fibonacci, arithmetic, geometric):")
        self.label.pack()

        self.relation_entry = Entry(master)
        self.relation_entry.pack()

        self.initial_conditions_label = Label(master, text="Enter Initial Conditions (comma-separated):")
        self.initial_conditions_label.pack()

        self.initial_conditions_entry = Entry(master)
        self.initial_conditions_entry.pack()

        self.n_terms_label = Label(master, text="Enter Number of Terms:")
        self.n_terms_label.pack()

        self.n_terms_entry = Entry(master)
        self.n_terms_entry.pack()

        self.compute_button = Button(master, text="Compute", command=self.compute)
        self.compute_button.pack()

        self.visualize_button = Button(master, text="Visualize", command=self.visualize)
        self.visualize_button.pack()

        self.result_text = Text(master, height=10, width=50)
        self.result_text.pack()

    def compute(self):
        relation = self.relation_entry.get().strip().lower()
        initial_conditions = self.initial_conditions_entry.get().split(',')
        initial_conditions = [int(x.strip()) for x in initial_conditions]
        n_terms = int(self.n_terms_entry.get().strip())

        terms = solve_recurrence(relation, initial_conditions, n_terms)
        self.result_text.delete(1.0, END)
        self.result_text.insert(END, f"Computed Terms: {terms}\n")

    def visualize(self):
        relation = self.relation_entry.get().strip().lower()
        initial_conditions = self.initial_conditions_entry.get().split(',')
        initial_conditions = [int(x.strip()) for x in initial_conditions]
        n_terms = int(self.n_terms_entry.get().strip())

        terms = solve_recurrence(relation, initial_conditions, n_terms)
        visualize_sequence(terms)

if __name__ == "__main__":
    root = Tk()
    gui = RecurrenceSolverGUI(root)
    root.mainloop()