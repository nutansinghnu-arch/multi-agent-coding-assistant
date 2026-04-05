from agents.coder import coder_agent
from agents.debugger import debugger_agent
from agents.reviewer import reviewer_agent
from agents.doc_writer import doc_agent
import os
from datetime import datetime

def save_output(code, docs):
    os.makedirs("output", exist_ok=True)

    with open("output/code.py", "w", encoding="utf-8") as f:
        f.write(code)

    with open("output/README.md", "w", encoding="utf-8") as f:
        f.write(docs)

def log_activity(user_input):
    os.makedirs("logs", exist_ok=True)

    with open("logs/logs.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {user_input}\n")

def run_system(user_input):
    log_activity(user_input)

    code = coder_agent(user_input).content
    fixed_code = debugger_agent(code).content
    reviewed_code = reviewer_agent(fixed_code).content
    docs = doc_agent(reviewed_code).content

    save_output(reviewed_code, docs)

    return reviewed_code, docs