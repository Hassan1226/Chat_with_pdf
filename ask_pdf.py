import ollama
import streamlit as st
from pypdf import PdfReader

MODEL = "llama3.2:3b"  # check the name with: ollama list


# Send the PDF text (and a question) to the model
def ask(document, question, **extra):
    instructions = (
        "Answer questions using only this information. "
        "If the answer is not there, say \"I don't know\".\n\n" + document
    )
    return ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": instructions},
            {"role": "user", "content": question},
        ],
        keep_alive="30m",  # keep the model in memory
        **extra,
    )


st.set_page_config(page_title="Talk To Your PDF", page_icon="💬")
st.title("Ask about the Document")

# Remember the PDF text and the chat between clicks
if "document" not in st.session_state:
    st.session_state.document = ""
    st.session_state.messages = []

# Sidebar: choose and load the PDF
with st.sidebar:
    st.header("Your PDF")
    file = st.file_uploader("Choose a PDF", type="pdf")

    if st.button("Load PDF", type="primary", disabled=file is None):
        with st.spinner("Reading your PDF. This can take a minute..."):
            text = "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)

            if text.strip():
                # Warm up: the model reads the PDF now, so later answers start faster
                ask(text, "Say OK.", options={"num_ctx": 4096, "num_predict": 1})
                st.session_state.document = text
                st.session_state.messages = []
                st.success("Ready. Ask your question.")
            else:
                st.error("No text found. Use a PDF with selectable text.")

    if st.button("Clear chat"):
        st.session_state.messages = []

# Stop here until a PDF is loaded
if not st.session_state.document:
    st.info("Choose a PDF in the sidebar, then press Load PDF.")
    st.stop()

# Show earlier messages
for message in st.session_state.messages:
    st.chat_message(message["role"]).markdown(message["content"])

# Answer a new question
question = st.chat_input("Ask me anything about the document")

if question:
    st.chat_message("user").markdown(question)

    response = ask(st.session_state.document, question,
                   options={"num_ctx": 4096}, stream=True)

    # Show the answer word by word
    with st.chat_message("assistant"):
        box = st.empty()  # a space we keep updating
        answer = ""
        for part in response:
            answer = answer + part["message"]["content"]
            box.markdown(answer)

    st.session_state.messages.append({"role": "user", "content": question})
    st.session_state.messages.append({"role": "assistant", "content": answer})
