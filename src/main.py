import streamlit as st
from PyPDF2 import PdfReader
from pdf2image import convert_from_path
import pytesseract
from PIL import Image
#location "C:\Users\Solim\OneDrive\Desktop\MyTutor-AI"
st.set_page_config(page_title="MyTutor AI", layout="wide")

st.title("MyTutor AI")
st.write("Meet your AI tutor — upload your course materials and get personalized flashcards, quizzes, and practice tests in seconds.")
tabs = st.tabs(["Upload", "Flashcards", "Mock Test", "Ask Questions"])#streamlit tab navigation

# ____________Upload______
with tabs[0]:
    uploaded_file = st.file_uploader("Upload a PDF ", type=["pdf"])

    topic = st.text_input("Enter a chapter or topic")
    text=""


    if uploaded_file:
        with open(f"data/{uploaded_file.name}", "wb") as f:
            f.write(uploaded_file.getbuffer())
        file_path = f"data/{uploaded_file.name}" 


        reader= PdfReader(file_path) #text extraction logic
        for page in reader.pages:
            text+=page.extract_text()


        #fallback for handwritten notes using OCR 
        if not text.strip():
            image= convert_from_path(file_path)
            for im in image:
                text+=pytesseract.image_to_string(im)
            
        if text.strip():
            st.text_area(" Text Preview:", text[:2000], height=300) #For Testing
            st.success("Text extracted successfully!")

        else:
            st.error("Could not extract any text from this file.")


# _____Flashcards__________
with tabs[1]:
    st.info("Flashcards")

#_________Mock Tests______
with tabs[2]:
    st.info("Mock tests ")

#_____Q&A_________

