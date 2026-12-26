import streamlit as st
import pandas as pd
import uuid
from io import BytesIO
from docx import Document
from pypdf import PdfReader
from PII_Detecting_Masking.PII_Analyser import detect_pii
from PII_Detecting_Masking.TokenManager import TokenManager
from PII_Detecting_Masking.PII_Masker import mask_document
from PII_Restoring.PII_Restorer import restore_document
from PII_Database.PII_DB_Connection import (create_database,save_mappings,get_mappings)
from Utility.UI_Styling import ui_stylr

#page config
st.set_page_config(page_title="Privora AI | Document Protection",page_icon="🛡️",layout="wide",initial_sidebar_state="collapsed")

#ui style
ui_stylr()

#db initialized
create_database()

#session
defaults = {"masked_document": None,"session_id": None,"detected_entities": [],"restored_document": None,"token_mappings": {},"original_document": None,"uploaded_filename": None}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

#func to extract doc
def extract_document_text(uploaded_file):
    file_name = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()
    #text doc
    if file_name.endswith(".txt"):
        try:
            return file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            return file_bytes.decode("latin-1")
    #word doc
    elif file_name.endswith(".docx"):
        doc = Document(BytesIO(file_bytes))
        paragraphs = [paragraph.text for paragraph in doc.paragraphs] 
        return "\n".join(paragraphs)
    #pdf doc
    elif file_name.endswith(".pdf"):
        pdf = PdfReader(BytesIO(file_bytes))
        pages = []
        for page in pdf.pages:
            pages.append(page.extract_text() or "")
        return "\n".join(pages)
    else:
        raise ValueError("Unsupported document format.")


#header
header_col1, header_col2 = st.columns([4, 1])

with header_col1:
    st.markdown(
        '<div class="brand">🛡️ PRIVORA AI</div>',
        unsafe_allow_html=True)
    st.markdown(
        '<div class="tagline">'
        'INTELLIGENT DOCUMENT PRIVACY & PROTECTION'
        '</div>',
        unsafe_allow_html=True)
with header_col2:
    st.markdown(
        '<div style="text-align:right;padding-top:12px;">'
        '<span class="status">● SYSTEM ACTIVE</span>'
        '</div>',
        unsafe_allow_html=True)

st.divider()
# upload
st.markdown(
    '<div class="section-title">'
    'Document Security Center'
    '</div>',
    unsafe_allow_html=True)
st.markdown(
    '<div class="description">'
    'Upload your document to identify and protect '
    'sensitive personal information using AI-powered PII detection.'
    '</div>',
    unsafe_allow_html=True)
st.write("")
uploaded_file = st.file_uploader(
    "Upload your document",
    type=["txt", "pdf", "docx"],
    help="Supported formats: TXT, PDF and DOCX")

#sucess
if uploaded_file:
    st.success(
        f"Document uploaded successfully: {uploaded_file.name}")
    st.caption(
        f"File size: {uploaded_file.size / 1024:.2f} KB")
col1, col2, col3 = st.columns(3)
with col1:
    if uploaded_file:
        if st.button("🔍  Scan & Protect Document",use_container_width=True):
            try:
                with st.spinner("Analyzing document and protecting sensitive information..."):
                    # Extracting documentt
                    document = extract_document_text(uploaded_file)
                    if not document.strip():
                        raise ValueError("The uploaded document contains no extractable text.")
                    session_id = f"DOC_{uuid.uuid4().hex}"
                    # Initializing token manager
                    token_manager = TokenManager()
                    # Detect PII
                    detected_entities = detect_pii(document)
                    # Mask document
                    masked_document, detected_entities = mask_document(document,token_manager)
                    # Save mappings to SQLite
                    save_mappings(token_manager,session_id)
                    # Save results in session state
                    st.session_state.session_id = session_id
                    st.session_state.original_document = document
                    st.session_state.uploaded_filename = uploaded_file.name
                    st.session_state.masked_document = masked_document
                    st.session_state.restored_document = None
                st.success("Document successfully scanned and protected!")
            except Exception as e:
                st.error(f"Document processing failed: {e}")
with col2:
    #original and masked doc
    if st.session_state.masked_document is not None:
        # Download
        st.download_button(
            label="⬇️ Download Protected Document",
            data=st.session_state.masked_document,
            file_name="privora_masked_document.txt",
            mime="text/plain",
            use_container_width=True
        )
with col3:
    #restore original from masked
    if st.session_state.masked_document is not None:
        restored_document = restore_document(st.session_state.masked_document,st.session_state.session_id)
        st.session_state.restored_document = (restored_document)
        #download restored
        if st.session_state.restored_document is not None:
            st.download_button(
                "Restore and Download Document",data=st.session_state.restored_document,file_name="privora_restored_document.txt",
                mime="text/plain",use_container_width=True)

#foot
st.divider()

st.markdown("""
<div class="footer">
    <b>PRIVORA AI</b><br>
    Intelligent PII Detection & Masking<br>
    Service 1 | Enterprise Data Privacy & Protection
</div>
""", unsafe_allow_html=True)
