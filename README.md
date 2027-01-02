<img src="./python-utilities.jpg" width="100%" alt="Python Utilities — three command-line tools">

# Python utilities

A desktop task manager and three small command-line exercises. This is the maintained collection. The desktop version is a follow-up implementation that adds local storage to the original task-list exercise.

[Desktop task manager](#desktop-task-manager) · [Browser previews](https://portfolio-2e1c.vercel.app/#utilities) · [Test workflow](.github/workflows/tests.yml)

[Contact book](#contact-book) &nbsp; · &nbsp; [To-do list](#to-do-list) &nbsp; · &nbsp; [Calculator](#calculator)

## Quick start

```bash
git clone https://github.com/souravnair15/MINI-PROJECT.git
cd MINI-PROJECT
```

Run any command below from the project folder. If you normally use `python3` or `py`, use that command in place of `python`. Keep the quotation marks around filenames with spaces.

## Desktop task manager

Run `python task_manager.py` with Python 3.10+ and Tk support. No third-party packages are needed.

1. Enter a task and press Enter.
2. Select a row to edit it or mark it complete. Press Space to toggle its status.
3. Close the window and launch the app again. The title and completion state are restored.
4. Select a task and choose **Delete** to remove it after confirmation.

SQLite stores the data in `~/.sourav_tasks.sqlite3` on the local machine. Task IDs stay stable even when two titles match. Closing the app does not sync data to a server. The portfolio uses separate browser storage.

[Desktop implementation](task_manager.py) · [Storage and restart tests](test_task_manager.py)

## Terminal exercises

### Contact book

```bash
python "Contact Book Application"
```

Add a contact with **1**, then choose **3** to search. For example, a search for `RAO` finds `Asha Rao`. You can also enter part of the phone number. Choose **4** to edit a contact and press Enter to keep a field unchanged.

[Read the code](Contact%20Book%20Application)

### To-do list

```bash
python "to do list"
```

Add two tasks with **1** and view them with **2**. Choose **3** to remove the first task by number. The list renumbers the second task automatically.

[Read the code](to%20do%20list)

### Calculator

```bash
python calculator
```

Choose **4** for division and enter `9` followed by `4`. The result is `2.25`. If the divisor is zero, the calculator prints a message and exits.

[Read the code](calculator)

<details>
<summary>Watch a sample calculation</summary>

![Calculator session dividing 9 by 4 to get 2.25](./calculator-demo.gif)

</details>

## Run the tests

```bash
python -m unittest -v
```

Six storage tests open temporary SQLite databases, including a close-and-reopen test. Nine command-line tests start each script in a fresh process, enter sample answers and check its output. They cover contact search and edits, task renumbering, invalid choices and division by zero.

---

Terminal contacts and tasks last for the current session. The desktop task manager saves changes between sessions. The calculator performs one calculation per run.

[More projects by Sourav Sudhakar](https://github.com/souravnair15)
