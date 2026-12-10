import streamlit as st
from dotenv import load_dotenv


load_dotenv()

st.set_page_config(
    page_title="Intelligent Content Analyzer",
    page_icon=":bar_chart:",
    layout="wide",
)

st.title("Intelligent Content Categorization")
st.write("Project initialization completed.")
