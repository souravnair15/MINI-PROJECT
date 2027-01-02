"""Exercise real Tk controls, then close and reopen the temporary database.

Run with 'python desktop_smoke.py' or 'xvfb-run -a python desktop_smoke.py'.
"""
import sqlite3
import tempfile
import tkinter as tk
from contextlib import closing
from pathlib import Path
from tkinter import ttk
from unittest.mock import patch

from task_manager import Tasks, show


def descendants(node):
    for child in node.winfo_children():
        yield child
        yield from descendants(child)


def exercise(window, reopened):
    try:
        window.update()
        widgets = list(descendants(window))
        entry = next(w for w in widgets if isinstance(w, ttk.Entry))
        rows = next(w for w in widgets if isinstance(w, ttk.Treeview))
        buttons = {w.cget("text"): w for w in widgets if isinstance(w, ttk.Button)}
        if not reopened:
            entry.insert(0, "Write notes")
            buttons["Add"].invoke()
            buttons["Done / reopen"].invoke()
            with patch("tkinter.simpledialog.askstring", return_value="Review notes"):
                buttons["Edit"].invoke()
        assert len(rows.get_children()) == 1
        item = rows.get_children()[0]
        assert rows.set(item, "name") == "Review notes"
        assert rows.set(item, "state") == "Done"
        if reopened:
            rows.selection_set(item)
            with patch("tkinter.messagebox.askyesno", return_value=True):
                buttons["Delete"].invoke()
            assert not rows.get_children()
    finally:
        window.destroy()


def run():
    with tempfile.TemporaryDirectory() as directory:
        for reopened in (False, True):
            with closing(sqlite3.connect(Path(directory) / "tasks.sqlite")) as db:
                with patch.object(tk.Tk, "mainloop", lambda root: exercise(root, reopened)):
                    show(Tasks(db))
    print("Desktop add, complete, edit, restart and delete passed.")


if __name__ == "__main__":
    run()
