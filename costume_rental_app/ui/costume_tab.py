import tkinter as tk
from tkinter import messagebox, ttk

from costume_rental_app.models.costume import Costume
from costume_rental_app.services.costume_service import CostumeService
from costume_rental_app.ui.base_window import BaseTab


class CostumeTab(BaseTab):
    def __init__(self, parent: ttk.Notebook, costume_service: CostumeService) -> None:
        super().__init__(parent)
        self.costume_service = costume_service
        self.selected_id: int | None = None
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        form = ttk.LabelFrame(self, text="Costume")
        form.pack(fill="x", padx=8, pady=8)

        self.code_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.model_var = tk.StringVar()
        self.genre_var = tk.StringVar()
        self.color_var = tk.StringVar()
        self.price_var = tk.StringVar(value="0")
        self.search_var = tk.StringVar()

        fields = [
            ("Code", self.code_var), ("Name", self.name_var), ("Model", self.model_var),
            ("Genre", self.genre_var), ("Color", self.color_var), ("Price", self.price_var),
        ]
        for idx, (label, var) in enumerate(fields):
            ttk.Label(form, text=label).grid(row=idx, column=0, sticky="w", padx=4, pady=2)
            ttk.Entry(form, textvariable=var, width=40).grid(row=idx, column=1, sticky="ew", padx=4, pady=2)

        actions = ttk.Frame(form)
        actions.grid(row=0, column=2, rowspan=6, padx=8)
        ttk.Button(actions, text="Add", command=self.add).pack(fill="x", pady=2)
        ttk.Button(actions, text="Update", command=self.update).pack(fill="x", pady=2)
        ttk.Button(actions, text="Delete", command=self.delete).pack(fill="x", pady=2)
        ttk.Button(actions, text="Clear", command=self.clear_form).pack(fill="x", pady=2)

        search_bar = ttk.Frame(self)
        search_bar.pack(fill="x", padx=8)
        ttk.Entry(search_bar, textvariable=self.search_var).pack(side="left", fill="x", expand=True)
        ttk.Button(search_bar, text="Search", command=self.refresh).pack(side="left", padx=4)
        ttk.Button(search_bar, text="Refresh", command=self._refresh_all).pack(side="left")

        cols = ("id", "code", "name", "model", "genre", "color", "price")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for col, title, width in [
            ("id", "ID", 60), ("code", "Code", 90), ("name", "Name", 170),
            ("model", "Model", 100), ("genre", "Genre", 100), ("color", "Color", 90), ("price", "Price", 90),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width)
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def _refresh_all(self) -> None:
        self.search_var.set("")
        self.refresh()

    def refresh(self) -> None:
        self.clear_tree(self.tree)
        costumes = self.costume_service.find_costumes(self.search_var.get())
        for c in costumes:
            self.tree.insert("", "end", values=(c.id, c.code, c.name, c.model, c.genre, c.color, f"{c.price:,.0f}"))

    def on_select(self, _event) -> None:
        item = self.tree.focus()
        if not item:
            return
        values = self.tree.item(item, "values")
        self.selected_id = int(values[0])
        self.code_var.set(values[1])
        self.name_var.set(values[2])
        self.model_var.set(values[3])
        self.genre_var.set(values[4])
        self.color_var.set(values[5])
        self.price_var.set(str(values[6]).replace(",", ""))

    def add(self) -> None:
        try:
            self.costume_service.create_costume(
                Costume(
                    code=self.code_var.get(),
                    name=self.name_var.get(),
                    model=self.model_var.get(),
                    genre=self.genre_var.get(),
                    color=self.color_var.get(),
                    price=float(self.price_var.get()),
                )
            )
            self.clear_form()
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Costume", str(exc))

    def update(self) -> None:
        if not self.selected_id:
            return
        try:
            self.costume_service.update_costume(
                Costume(
                    id=self.selected_id,
                    code=self.code_var.get(),
                    name=self.name_var.get(),
                    model=self.model_var.get(),
                    genre=self.genre_var.get(),
                    color=self.color_var.get(),
                    price=float(self.price_var.get()),
                )
            )
            self.refresh()
        except Exception as exc:
            messagebox.showerror("Costume", str(exc))

    def delete(self) -> None:
        if not self.selected_id:
            return
        if messagebox.askyesno("Costume", "Delete selected costume?"):
            try:
                self.costume_service.delete_costume(self.selected_id)
                self.clear_form()
                self.refresh()
            except Exception as exc:
                messagebox.showerror("Costume", str(exc))

    def clear_form(self) -> None:
        self.selected_id = None
        self.code_var.set("")
        self.name_var.set("")
        self.model_var.set("")
        self.genre_var.set("")
        self.color_var.set("")
        self.price_var.set("0")
