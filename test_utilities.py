"""Black-box tests for the three interactive Python scripts."""
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parent
CONTACT = "Contact Book Application"
TASKS = "to do list"
PERSON = ("1", "Asha Rao", "5550100", "asha@example.com", "Bengaluru")


def session(script, *answers):
    result = subprocess.run(
        [sys.executable, "-I", str(ROOT / script)],
        input="\n".join(answers) + "\n",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True,
        timeout=5,
    )
    if result.returncode:
        raise AssertionError(result.stdout)
    return result.stdout


class UtilityTests(unittest.TestCase):
    def test_all_operations(self):
        for choice, x, y, expected in [
            ("1", "0.5", "2", "2.5"),
            ("2", "2", "3", "-1.0"),
            ("3", "2.5", "4", "10.0"),
            ("4", "9", "4", "2.25"),
        ]:
            with self.subTest(choice=choice):
                output = session("calculator", choice, x, y)
                self.assertEqual(output.split("Result: ")[-1].strip(), expected)

    def test_division_by_zero(self):
        output = session("calculator", "4", "8", "0")
        self.assertIn("Division by zero is not allowed", output)

    def test_unknown_operation(self):
        self.assertIn("Invalid choice!", session("calculator", "9", "2", "3"))

    def test_removal_renumbers_tasks(self):
        output = session(TASKS, "1", "Review", "1", "Ship", "3", "1", "2", "4")
        after = output.split("Removed task: Review")[-1]
        self.assertIn("1. Ship", after)
        self.assertNotIn("1. Review", after)

    def test_invalid_numbers_keep_the_list_intact(self):
        output = session(TASKS, "1", "Review", "3", "0", "3", "abc", "2", "4")
        self.assertIn("Invalid task number.", output)
        self.assertIn("1. Review", output.split("Please enter a valid number.")[1])

    def test_empty_task_list(self):
        self.assertIn("No tasks available.", session(TASKS, "3", "4"))

    def test_contact_search_by_name_and_partial_phone(self):
        output = session(CONTACT, *PERSON, "3", "RAO", "3", "0100", "6")
        self.assertEqual(output.count("Name: Asha Rao"), 2)

    def test_contact_update_preserves_blank_fields(self):
        output = session(CONTACT, *PERSON, "4", "asha rao", "5550101", "", "", "3", "asha", "6")
        self.assertIn("Phone: 5550101", output)
        self.assertIn("Email: asha@example.com", output)
        self.assertIn("Address: Bengaluru", output)

    def test_deleted_contact_is_gone(self):
        output = session(CONTACT, *PERSON, "5", "Asha Rao", "3", "Rao", "2", "6")
        self.assertIn("Contact deleted successfully!", output)
        self.assertIn("Contact not found.", output)
        self.assertIn("No contacts available.", output)


if __name__ == "__main__":
    unittest.main()
