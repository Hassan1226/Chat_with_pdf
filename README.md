# Chat with PDF

Ask questions about a PDF using a local AI model. It is built with Python, Streamlit and Ollama. Your PDF is processed on your own computer.

## Requirements

- Python 3
- [Ollama](https://ollama.com)
- The model `llama3.2:1b` (or change `MODEL` in `ask_pdf.py`)

## Setup

```bash
ollama pull llama3.2:1b
pip install streamlit ollama pypdf
```

## Run

```bash
streamlit run ask_pdf.py
```

1. Choose a PDF in the sidebar.
2. Press **Load PDF**.
3. Type your question.

## Demo 

https://github.com/user-attachments/assets/e1bc6622-656f-4ad2-8476-b604e7596f47

## Limitations

- Works best with short PDFs of a few pages.
- Scanned (image only) PDFs are not supported.
- Each question is answered on its own, without chat memory.
- Small models can make mistakes, so check important answers.
