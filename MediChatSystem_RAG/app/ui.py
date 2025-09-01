# Enablng users to upload a PDF

import streamlit as st

def pdf_uploader():
    return st.sidebar.file_uploader("Choose a PDF file", type="pdf", accept_multiple_files=True, 
                                             help="Upload one or more PDF files to extract information.")