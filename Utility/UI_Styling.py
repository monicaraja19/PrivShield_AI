import streamlit as st
#func for ui styling
def ui_stylr():
    return st.markdown("""
<style>

.stApp {
    background-color: #061426;
    color: #EAF3FF;
}

/* Document Upload Area */

[data-testid="stFileUploader"] {
    background: #10243B !important;
    border: 1px dashed #5DB7FF !important;
    border-radius: 14px !important;
    padding: 20px !important;
}

[data-testid="stFileUploader"] label {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

[data-testid="stFileUploader"] section {
    background: #142D48 !important;
    border: 1px solid #42617F !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploader"] section > div {
    color: #EAF3FF !important;
}

[data-testid="stFileUploader"] button {
    background: #1688E8 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

[data-testid="stFileUploader"] button:hover {
    background: #5DB7FF !important;
    color: #061426 !important;
}

[data-testid="stFileUploader"] small {
    color: #AFC5DC !important;
}

[data-testid="stSidebar"] {
    display: none;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Header */

.brand {
    font-size: 30px;
    font-weight: 800;
    color: #5DB7FF;
    letter-spacing: 0.5px;
}

.tagline {
    color: #91AAC5;
    font-size: 12px;
    letter-spacing: 2px;
}

.status {
    background: #103D32;
    color: #5CE0A0;
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

/* Section headings */

.section-title {
    color: #EAF3FF;
    font-size: 21px;
    font-weight: 700;
}

.description {
    color: #AFC5DC;
    font-size: 14px;
}

/* Upload section */

[data-testid="stFileUploader"] {
    background: #10243B;
    border: 1px dashed #3976A8;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

/* Metrics */

div[data-testid="stMetric"] {
    background: #10243B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #244565;
}

div[data-testid="stMetricLabel"] {
    color: #AFC5DC;
}

div[data-testid="stMetricValue"] {
    color: #5DB7FF;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    background: #1688E8;
    color: white;
    border: none;
    border-radius: 8px;
    height: 45px;
    font-weight: 600;
    width: 100%;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #5DB7FF;
    color: #061426;
}

/* Text areas */

textarea {
    background: #10243B !important;
    color: #EAF3FF !important;
    border-radius: 10px !important;
}

/* Tables */

[data-testid="stDataFrame"] {
    border: 1px solid #244565;
    border-radius: 10px;
}

/* Footer */

.footer {
    text-align: center;
    color: #819BB7;
    font-size: 12px;
    padding: 20px;
}

hr {
    border-color: #244565;
}

</style>
""", unsafe_allow_html=True)