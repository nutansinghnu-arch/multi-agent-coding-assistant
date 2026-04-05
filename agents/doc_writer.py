from utils.llm import get_llm

def doc_agent(code):
    llm = get_llm()
    return llm.invoke(f"Write documentation for this code:\n{code}")