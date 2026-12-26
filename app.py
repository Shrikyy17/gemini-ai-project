
import streamlit as st
from pypdf import PdfReader

st.title("📚 Chat with PDF")
st.subheader("Your AI Document Assistant")

st.write("Upload your PDF and explore your notes!")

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
    st.text_area("Your PDF content:", text, height=300)
