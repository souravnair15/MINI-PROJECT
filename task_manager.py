"""An offline Tk task list with a SQLite store. Start with python task_manager.py."""
from contextlib import closing
from pathlib import Path
import sqlite3


class Tasks:
    def __init__(self, connection):
        self.db = connection
        with self.db:
            self.db.execute("""CREATE TABLE IF NOT EXISTS task (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL CHECK(length(title) BETWEEN 1 AND 160),
                done INTEGER NOT NULL DEFAULT 0 CHECK(done IN (0,1)))""")

    @staticmethod
    def title(text):
        value = text.strip()
        if not 1 <= len(value) <= 160:
            raise ValueError("Enter between 1 and 160 characters.")
        return value

    def all(self):
        return self.db.execute("SELECT id, title, done FROM task ORDER BY id").fetchall()

    def add(self, name):
        with self.db:
            return self.db.execute("INSERT INTO task(title) VALUES (?)",
                                   (self.title(name),)).lastrowid

    def _update(self, sql, values):
        with self.db:
            if self.db.execute(sql, values).rowcount != 1:
                raise ValueError("That task no longer exists. Select another task.")

    def rename(self, task_id, name):
        self._update("UPDATE task SET title=? WHERE id=?", (self.title(name), task_id))

    def toggle(self, task_id):
        self._update("UPDATE task SET done=1-done WHERE id=?", (task_id,))

    def delete(self, task_id):
        self._update("DELETE FROM task WHERE id=?", (task_id,))


def show(tasks):
    import tkinter as tk
    from tkinter import messagebox, simpledialog, ttk

    root = tk.Tk()
    root.title("Tasks · Local to this computer")
    root.minsize(480, 320)
    root.geometry("670x440")
    frame = ttk.Frame(root, padding=20)
    frame.pack(fill="both", expand=True)
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(2, weight=1)
    ttk.Label(frame, text="My tasks", font=("TkDefaultFont", 19, "bold")).grid(sticky="w")
    entry = ttk.Entry(frame, font=("TkDefaultFont", 12))
    entry.grid(row=1, column=0, sticky="ew", pady=14)
    rows = ttk.Treeview(frame, columns=("state", "name"), show="headings", selectmode="browse")
    rows.heading("state", text="Status")
    rows.heading("name", text="Task")
    rows.column("state", stretch=False, width=80)
    rows.column("name", width=320)
    rows.grid(row=2, column=0, columnspan=2, sticky="nsew")
    scroll = ttk.Scrollbar(frame, command=rows.yview)
    scroll.grid(row=2, column=2, sticky="ns")
    rows.configure(yscrollcommand=scroll.set)
    buttons = ttk.Frame(frame)
    buttons.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 0))
    count = ttk.Label(buttons)
    count.pack(side="right")

    def refresh(selected=None):
        data = tasks.all()
        rows.delete(*rows.get_children())
        for task_id, name, done in data:
            rows.insert("", "end", iid=str(task_id), values=("Done" if done else "Open", name))
        if selected is not None and rows.exists(str(selected)):
            rows.selection_set(str(selected))
            rows.see(str(selected))
        count.configure(text=f"{sum(row[2] for row in data)} of {len(data)} done")

    def run(choice):
        try:
            if choice == "Add":
                selected = tasks.add(entry.get())
                entry.delete(0, "end")
                entry.focus_set()
            else:
                if not rows.selection():
                    raise ValueError("Select a task first.")
                selected = int(rows.selection()[0])
                name = rows.set(str(selected), "name")
                if choice == "Edit":
                    updated = simpledialog.askstring("Edit task", "Task", initialvalue=name, parent=root)
                    if updated is None:
                        return
                    tasks.rename(selected, updated)
                elif choice == "Done / reopen":
                    tasks.toggle(selected)
                elif choice == "Delete":
                    if not messagebox.askyesno("Delete task", f"Delete “{name}”?", parent=root):
                        return
                    tasks.delete(selected)
                    selected = None
            refresh(selected)
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Could not save", str(error), parent=root)
            refresh()

    ttk.Button(frame, text="Add", command=lambda: run("Add")).grid(row=1, column=1, padx=(8, 0))
    for label in ("Done / reopen", "Edit", "Delete"):
        ttk.Button(buttons, text=label, command=lambda key=label: run(key)).pack(side="left", padx=(0, 6))
    entry.bind("<Return>", lambda _: run("Add"))
    rows.bind("<Double-1>", lambda _: run("Edit"))
    rows.bind("<space>", lambda _: run("Done / reopen"))
    refresh()
    entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    with closing(sqlite3.connect(Path.home() / ".sourav_tasks.sqlite3")) as db:
        show(Tasks(db))
