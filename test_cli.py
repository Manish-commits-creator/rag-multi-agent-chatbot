# test/test_cli.py

import subprocess

def test_summarize_pdf():
    result = subprocess.run([
        "python", "backend/main.py",
        "--query", "Summarize the document",
        "--file", "test/test_sample.pdf"
    ], capture_output=True, text=True)
    print("\n[SUMMARY OUTPUT]\n", result.stdout)


def test_write_email():
    result = subprocess.run([
        "python", "backend/main.py",
        "--query", "Write an apology email to the customer",
        "--file", "test/test_sample.pdf"
    ], capture_output=True, text=True)
    print("\n[EMAIL OUTPUT]\n", result.stdout)


def test_code_question():
    result = subprocess.run([
        "python", "backend/main.py",
        "--query", "Fix the bug in this Python function"
    ], capture_output=True, text=True)
    print("\n[CODE OUTPUT]\n", result.stdout)


def test_web_search():
    result = subprocess.run([
        "python", "backend/main.py",
        "--query", "Search the latest news on AI regulations"
    ], capture_output=True, text=True)
    print("\n[WEB SEARCH OUTPUT]\n", result.stdout)


if __name__ == "__main__":
    test_summarize_pdf()
    test_write_email()
    test_code_question()
    test_web_search()
