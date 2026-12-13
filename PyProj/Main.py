

import sys, os

sys.path.append(os.path.dirname(__file__))

import tkinter as tk
import Gui1 as gui

if __name__ == "__main__":
    root = tk.Tk()
    gui.setup_gui(root)
    root.mainloop()
