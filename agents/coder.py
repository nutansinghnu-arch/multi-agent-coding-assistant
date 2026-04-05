from utils.llm import get_llm

def coder_agent(prompt):
    llm = get_llm()
    return llm.invoke(f"""
Return ONLY Python code. No explanation.
Task:
{prompt}
""")