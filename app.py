# backend/main.py (Backend entry point for chatbot logic)

from agents.root_agent import run_query
from utils.pdf_parser import parse_pdf
import sys

# Simulate command line arguments or replace with API input
# Example: python main.py "Summarize the uploaded document" file.pdf
if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description="Multi-agent chatbot logic runner")
    parser.add_argument('--query', type=str, required=True, help='User query or task')
    parser.add_argument('--file', type=str, help='Path to PDF file')
    args = parser.parse_args()

    file_text = None
    if args.file:
        file_text = parse_pdf(args.file)

    result = run_query(query=args.query, doc=file_text)
    print("\n🧠 Final Output:\n")
    print(result)
