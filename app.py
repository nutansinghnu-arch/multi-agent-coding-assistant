import streamlit as st
from main import run_system

st.set_page_config(page_title="Multi-Agent Coding Assistant", layout="wide")

st.title(" Multi-Agent Coding Assistant")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Enter your coding task:")

if st.button("Generate"):
    if user_input:
        with st.spinner("Running agents..."):
            code, docs = run_system(user_input)

        st.session_state.history.append((user_input, code, docs))

for i, (inp, code, docs) in enumerate(st.session_state.history):
    st.subheader(f" Task {i+1}: {inp}")

    with st.expander(" Code"):
        st.code(code, language="python")

    with st.expander("Documentation"):
        st.markdown(docs)