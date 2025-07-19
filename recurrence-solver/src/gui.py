import tkinter as tk
from tkinter import ttk, messagebox
from recurrence import solve_recurrence
from visualizer import visualize_sequence

class RecurrenceSolverGUI:
    def __init__(self, master):
        self.master = master
        master.title("Recurrence Relation Solver and Visualizer")
        master.geometry("450x350")
        master.resizable(False, False)

        style = ttk.Style()
        style.theme_use('clam')

        main_frame = ttk.Frame(master, padding="15 15 15 15")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(main_frame, text="Recurrence Relation Solver & Visualizer", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=(0, 10))

        input_frame = ttk.LabelFrame(main_frame, text="Input", padding="10 10 10 10")
        input_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(input_frame, text="Relation Type:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.relation_entry = ttk.Combobox(input_frame, values=["fibonacci", "arithmetic", "geometric"], state="readonly")
        self.relation_entry.set("fibonacci")
        self.relation_entry.grid(row=0, column=1, pady=2, padx=5)

        ttk.Label(input_frame, text="Initial Conditions:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.initial_conditions_entry = ttk.Entry(input_frame)
        self.initial_conditions_entry.insert(0, "0,1")
        self.initial_conditions_entry.grid(row=1, column=1, pady=2, padx=5)

        ttk.Label(input_frame, text="Number of Terms:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.n_terms_entry = ttk.Entry(input_frame)
        self.n_terms_entry.insert(0, "10")
        self.n_terms_entry.grid(row=2, column=1, pady=2, padx=5)

        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))

        self.compute_button = ttk.Button(button_frame, text="Compute", command=self.compute)
        self.compute_button.pack(side=tk.LEFT, padx=10, ipadx=10)

        self.visualize_button = ttk.Button(button_frame, text="Visualize", command=self.visualize)
        self.visualize_button.pack(side=tk.LEFT, padx=10, ipadx=10)

        result_frame = ttk.LabelFrame(main_frame, text="Result", padding="10 10 10 10")
        result_frame.pack(fill=tk.BOTH, expand=True)

        self.result_text = tk.Text(result_frame, height=6, width=50, font=("Consolas", 11))
        self.result_text.pack(fill=tk.BOTH, expand=True)

    def compute(self):
        try:
            relation = self.relation_entry.get().strip().lower()
            initial_conditions = self.initial_conditions_entry.get().split(',')
            initial_conditions = [int(x.strip()) for x in initial_conditions]
            n_terms = int(self.n_terms_entry.get().strip())

            terms = solve_recurrence(relation, initial_conditions, n_terms)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, f"Computed Terms:\n{terms}\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def visualize(self):
        try:
            relation = self.relation_entry.get().strip().lower()
            initial_conditions = self.initial_conditions_entry.get().split(',')
            initial_conditions = [int(x.strip()) for x in initial_conditions]
            n_terms = int(self.n_terms_entry.get().strip())

            terms = solve_recurrence(relation, initial_conditions, n_terms)
            visualize_sequence(terms)
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    gui = RecurrenceSolverGUI(root)
    root.mainloop()