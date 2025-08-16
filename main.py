# backend/main.py (Backend entry point for chatbot logic)
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.root_agent import run_query
from utils.pdf_parser import parse_pdf
import sys

import argparse
from agents.root_agent import run_query

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", type=str, required=True, help="Your query")
    parser.add_argument("--file", type=str, help="Optional document path")
    args = parser.parse_args()

    result = run_query(args.query, args.file)
    print(result)

# Simulate command line arguments or replace with API input
# Example: python main.py "Summarize the uploaded document" file.pdf
