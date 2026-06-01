import tkinter as tk
from tkinter import ttk


class BaseWindow:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root


class BaseTab(ttk.Frame):
    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent)

    @staticmethod
    def clear_tree(tree: ttk.Treeview) -> None:
        for item in tree.get_children():
            tree.delete(item)
