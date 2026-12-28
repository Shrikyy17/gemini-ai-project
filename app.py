
import streamlit as st
from pypdf import PdfReader
from google import genai

# Page configuration
st.set_page_config(page_title="Chat with PDF", page_icon="📚")

st.title("📚 Chat with PDF")
st.subheader("Your AI Document Assistant")

st.write("Upload your PDF and ask anything about it!")

st.write("API key loaded:", bool(st.secrets.get("GEMINI_API_KEY")))

# Gemini API connection
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# Upload PDF
pdf = st.file_uploader("Upload your PDF", type="pdf")

if pdf is not None:

    reader = PdfReader(pdf)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    st.success("PDF uploaded successfully!")

    st.write("Total pages:", len(reader.pages))

    st.subheader("Extracted PDF Text")
    st.text_area("Your PDF content:", text, height=250)

    # Question answering section
    st.divider()
    st.subheader("🤖 Ask Questions About Your PDF")

    question = st.text_input(
        "Enter your question:"
    )

    if st.button("Ask Gemini"):

        if question.strip():

            with st.spinner("Gemini is thinking..."):

                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash",
                        contents=f"""
                        Answer the question using the PDF content below.

                        PDF CONTENT:
                        {text[:30000]}

                        QUESTION:
                        {question}
                        """
                    )

                    st.subheader("💡 AI Answer")
                    st.write(response.text)

                except Exception as e:
                    st.error(f"Error: {e}")

        else:
            st.warning("Please enter a question.")

