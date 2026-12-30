<img src="./python-utilities.jpg" width="100%" alt="Python Utilities — three command-line tools">

**Contact book, to-do list and calculator** in three standalone Python scripts. No installation beyond Python 3.6 or later is required.

[Contact book](#contact-book) &nbsp; · &nbsp; [To-do list](#to-do-list) &nbsp; · &nbsp; [Calculator](#calculator)

## Quick start

```bash
git clone https://github.com/souravnair15/MINI-PROJECT.git
cd MINI-PROJECT
```

Run any command below from the project folder. If you normally use `python3` or `py`, use that command in place of `python`. Keep the quotation marks around filenames with spaces.

### Contact book

```bash
python "Contact Book Application"
```

Add a contact with **1**, then choose **3** to search. For example, a search for `RAO` finds `Asha Rao`. You can also enter part of the phone number. Choose **4** to edit a contact and press Enter to keep a field unchanged.

[Read the code](Contact%20Book%20Application) · [Full example](https://github.com/souravnair15/contact-book#try-a-search-and-an-update)

### To-do list

```bash
python "to do list"
```

Add two tasks with **1** and view them with **2**. Choose **3** to remove the first task by number. The list renumbers the second task automatically.

[Read the code](to%20do%20list) · [Sample session](https://github.com/souravnair15/to-do-list#try-it)

### Calculator

```bash
python calculator
```

Choose **4** for division and enter `9` followed by `4`. The result is `2.25`. If the divisor is zero, the calculator prints a message and exits.

[Read the code](calculator) · [All four operations](https://github.com/souravnair15/calculator#run)

<details>
<summary>Watch a sample calculation</summary>

![Calculator session dividing 9 by 4 to get 2.25](./calculator-demo.gif)

</details>

## Run the tests

```bash
python -m unittest -v
```

The tests start each script in a fresh process, enter sample answers and check its output. They cover contact search and edits, task renumbering, invalid choices and division by zero.

---

Contacts and tasks last for the current session. The calculator performs one calculation per run.

[More projects by Sourav Sudhakar](https://github.com/souravnair15)
