import ollama
from pypdf import PdfReader

# The model you downloaded (check the name with: ollama list)
MODEL = "llama3.2:3b"

# Open the PDF (keep it in the same folder as this file)
reader = PdfReader("about_me.pdf")

# Read the text from every page
text = ""
for page in reader.pages:
    text = text + page.extract_text() + "\n"

print("Ask me anything about the document. Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    # Stop the program
    if question == "exit":
        break

    # Give the model your information and the question
    prompt = f"""Here is information about the document:
{text}

Answer the question using only this information.
If the answer is not there, say "I don't know".

Question: {question}"""

    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"num_ctx": 8192},  # enough room to read the whole file
    )

    # Show the answer
    print("Bot:", response["message"]["content"])
