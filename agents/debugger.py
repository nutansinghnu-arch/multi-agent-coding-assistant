from utils.llm import get_llm

def debugger_agent(code):
    llm = get_llm()
    return llm.invoke(f"Fix this code:\n{code}")