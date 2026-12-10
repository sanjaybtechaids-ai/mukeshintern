import streamlit as st
from dotenv import load_dotenv


load_dotenv()

st.set_page_config(
    page_icon=":material/auto_awesome:",
    layout="wide",
)

CATEGORIES = [
    "Technology",
    "Artificial Intelligence",
    "Science",
    "Education",
    "Business",
    "Finance",
    "Health",
    "Sports",
    "Politics",
    "Entertainment",
    "Environment",
    "General",
]


def render_dashboard() -> None:
    st.title("Your content, in context", icon=":material/auto_awesome:", anchor=False)
    st.caption("A clear view of documents, topics, and extracted insights.")

    with st.container(border=True):
        st.subheader("Turn reading into understanding")
        st.write(
            "Analyze documents to discover their topic, key phrases, and a concise "
            "summary. Your workspace is ready for its first analysis."
        )
        with st.container(horizontal=True):
            st.page_link(
                ANALYZE_PAGE,
                label="Analyze text",
                icon=":material/edit_note:",
            )
            st.page_link(
                UPLOAD_PAGE,
                label="Upload a document",
                icon=":material/upload_file:",
            )

    with st.container(horizontal=True):
        st.metric(
            "Documents analyzed",
            "0",
            border=True,
            help="Analyzed documents will be counted here.",
        )
        st.metric(
            "Topic categories",
            str(len(CATEGORIES)),
            border=True,
            help="Categories planned for the initial classifier.",
        )
        st.metric(
            "Classification model",
            "Not trained",
            border=True,
            help="Predictions will be enabled after a labeled dataset is added.",
        )

    st.header("Category coverage", icon=":material/category:")
    st.caption("The initial classifier is planned to cover these 12 topics.")
    with st.container(border=True):
        with st.container(horizontal=True):
            for category in CATEGORIES:
                st.badge(category, color="blue")

    recent_col, roadmap_col = st.columns(2)
    with recent_col:
        with st.container(border=True, height="stretch"):
            st.subheader("Recent analyses")
            st.caption("Your analyzed documents and results will appear here.")
            st.page_link(
                HISTORY_PAGE,
                label="Open analysis history",
                icon=":material/history:",
            )

    with roadmap_col:
        with st.container(border=True, height="stretch"):
            st.subheader("Getting started")
            st.markdown(
                """
                1. Add text or upload a document.
                2. Review its category, keywords, and summary.
                3. Find it again in your analysis history.
                """
            )


def render_analyze_page() -> None:
    st.title("Analyze content", icon=":material/edit_note:", anchor=False)
    st.caption("Submit text for categorization, keywords, and a concise summary.")
    st.info(
        "Manual text analysis is planned for a later development phase. "
        "The input and analysis pipeline are not active yet.",
        icon=":material/construction:",
    )


def render_upload_page() -> None:
    st.title("Upload a document", icon=":material/upload_file:", anchor=False)
    st.caption("Bring PDF, DOCX, or TXT documents into your analysis workspace.")
    st.info(
        "Document upload and text extraction are planned for a later development "
        "phase. No files are processed yet.",
        icon=":material/construction:",
    )


def render_history_page() -> None:
    st.title("Analysis history", icon=":material/history:", anchor=False)
    st.caption("Search and revisit documents you have analyzed.")
    with st.container(border=True):
        st.subheader("No analyses yet")
        st.write(
            "When analysis and storage are available, your saved results will "
            "appear here."
        )


def render_about_page() -> None:
    st.title("Settings / About", icon=":material/settings:", anchor=False)
    st.caption("Project information and current implementation status.")

    with st.container(border=True):
        st.subheader("About this project")
        st.write(
            "Intelligent Content Analyzer is being built to categorize text, "
            "extract meaningful keywords, and create concise summaries."
        )

    with st.container(border=True):
        st.subheader("Implementation status")
        st.markdown(
            """
            - Dashboard and navigation: ready
            - Text processing and categorization: not implemented
            - Document extraction and history storage: not implemented
            """
        )
        st.caption(
            "Classification will not be presented as intelligent until it is "
            "trained and evaluated with labeled data."
        )


DASHBOARD_PAGE = st.Page(
    render_dashboard,
    title="Dashboard",
    icon=":material/dashboard:",
    help="See workspace status, planned categories, and recent analysis activity.",
    default=True,
)
ANALYZE_PAGE = st.Page(
    render_analyze_page,
    title="Analyze content",
    icon=":material/edit_note:",
    help="Prepare text for categorization, keyword extraction, and summarization.",
)
UPLOAD_PAGE = st.Page(
    render_upload_page,
    title="Upload document",
    icon=":material/upload_file:",
    help="Upload a PDF, DOCX, or TXT document for analysis.",
)
HISTORY_PAGE = st.Page(
    render_history_page,
    title="Analysis history",
    icon=":material/history:",
    help="Search and revisit previously analyzed documents.",
)
ABOUT_PAGE = st.Page(
    render_about_page,
    title="Settings / About",
    icon=":material/settings:",
    help="Review project information and implementation status.",
)

with st.sidebar:
    st.markdown("#### :material/auto_awesome: Content Analyzer")
    st.caption("A workspace for turning text into useful insights.")
    st.badge("Dashboard foundation", color="blue")

page = st.navigation(
    [DASHBOARD_PAGE, ANALYZE_PAGE, UPLOAD_PAGE, HISTORY_PAGE, ABOUT_PAGE],
    position="top",
)
page.run()
