from langchain_groq import ChatGroq

def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",   # fast & free model
        temperature=0.3,
        api_key="YOUR_API_KEY"

    )