import tkinter as tk
from gui import RecurrenceSolverGUI

def main():
    root = tk.Tk()
    app = RecurrenceSolverGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()