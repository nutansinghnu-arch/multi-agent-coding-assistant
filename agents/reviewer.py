from utils.llm import get_llm

def reviewer_agent(code):
    llm = get_llm()
    return llm.invoke(f"Improve this code:\n{code}")