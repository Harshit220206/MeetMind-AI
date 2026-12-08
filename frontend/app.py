import streamlit as st
import requests
import json
import html
import base64
from pathlib import Path
from datetime import datetime
import streamlit.components.v1 as components

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MeetMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CONFIGURATION
# =====================================================

API_BASE_URL = "http://127.0.0.1:8000"

BASE_DIR = Path(__file__).resolve().parent

LOGO_PATH = BASE_DIR / "ncu_logo.png"

# =====================================================
# SESSION STATE
# =====================================================

if "theme" not in st.session_state:
    st.session_state.theme = "Dark Mode"

if "current_meeting" not in st.session_state:
    st.session_state.current_meeting = None

if "selected_meeting_id" not in st.session_state:
    st.session_state.selected_meeting_id = None

# =====================================================
# THEME SETTINGS
# =====================================================

st.sidebar.markdown("## 🎨 Appearance")

theme = st.sidebar.radio(
    "Select Theme",
    ["Dark Mode", "Light Mode"],
    index=0 if st.session_state.theme == "Dark Mode" else 1,
    key="theme_selector"
)

st.session_state.theme = theme

if theme == "Dark Mode":

    BG = "#0E1117"
    SIDEBAR = "#161B27"
    CARD = "#1C2536"
    TEXT = "#F8FAFC"
    MUTED = "#A0AEC0"
    BORDER = "#344054"
    INPUT_BG = "#263247"
    ACCENT = "#8175FF"

else:

    BG = "#F4F7FB"
    SIDEBAR = "#FFFFFF"
    CARD = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#64748B"
    BORDER = "#DCE3ED"
    INPUT_BG = "#FFFFFF"
    ACCENT = "#635BFF"

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: {BG};
        color: {TEXT};
    }}

    [data-testid="stAppViewContainer"] {{
        background-color: {BG};
    }}

    [data-testid="stHeader"] {{
        background-color: {BG};
    }}

    [data-testid="stSidebar"] {{
        background-color: {SIDEBAR};
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stSidebar"] * {{
        color: {TEXT};
    }}

    h1, h2, h3, h4, h5, p, label {{
        color: {TEXT} !important;
    }}

    [data-testid="stMetric"] {{
        background-color: {CARD};
        padding: 22px;
        border-radius: 14px;
        border: 1px solid {BORDER};
    }}

    [data-testid="stMetricLabel"] {{
        color: {MUTED} !important;
    }}

    [data-testid="stMetricValue"] {{
        color: {TEXT} !important;
    }}

    .stTextInput input,
    .stTextArea textarea {{
        background-color: {INPUT_BG};
        color: {TEXT};
        border: 1px solid {BORDER};
        border-radius: 9px;
    }}

    .stSelectbox div[data-baseweb="select"] {{
        background-color: {INPUT_BG};
        color: {TEXT};
    }}

    [data-testid="stFileUploader"] {{
        background-color: {CARD};
        border: 1px dashed {ACCENT};
        border-radius: 12px;
        padding: 15px;
    }}

    .stButton button {{
        background-color: {ACCENT};
        color: white !important;
        border: none;
        border-radius: 9px;
        font-weight: 600;
        padding: 10px 20px;
    }}

    .stButton button:hover {{
        background-color: #5145CD;
        border: none;
        color: white !important;
    }}

    hr {{
        border-color: {BORDER};
    }}

    .main-card {{
        background-color: {CARD};
        padding: 22px;
        border-radius: 14px;
        border: 1px solid {BORDER};
        margin-bottom: 15px;
    }}

    .main-card h3 {{
        color: {TEXT};
    }}

    .main-card p {{
        color: {MUTED};
    }}

    .success-box {{
        background-color: #DCFCE7;
        color: #166534;
        padding: 13px;
        border-radius: 9px;
        margin: 10px 0;
    }}

    .info-box {{
        background-color: {CARD};
        color: {TEXT};
        padding: 14px;
        border-radius: 9px;
        border: 1px solid {BORDER};
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def check_backend():

    try:

        response = requests.get(
            f"{API_BASE_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.RequestException:

        return False


def get_meetings():

    try:

        response = requests.get(
            f"{API_BASE_URL}/meetings",
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        return data.get("meetings", [])

    except requests.RequestException:

        return []


def get_meeting_details(meeting_id):

    try:

        response = requests.get(
            f"{API_BASE_URL}/meetings/{meeting_id}",
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        return data.get("meeting", data)

    except requests.RequestException as error:

        st.error(f"Unable to fetch meeting: {error}")

        return None


def format_list(value):

    if value is None:

        return []

    if isinstance(value, list):

        return value

    if isinstance(value, str):

        if not value.strip():

            return []

        try:

            parsed = json.loads(value)

            if isinstance(parsed, list):

                return parsed

        except (json.JSONDecodeError, TypeError):

            pass

        return [
            item.strip("- •\n ")
            for item in value.split("\n")
            if item.strip()
        ]

    return []


def show_list(title, items, icon="📌"):

    st.subheader(f"{icon} {title}")

    items = format_list(items)

    if items:

        for item in items:

            st.markdown(f"- {item}")

    else:

        st.info(f"No {title.lower()} found.")


# =====================================================
# PRINT REPORT FUNCTION
# =====================================================

def get_meeting_date(meeting):

    date_value = (
        meeting.get("meeting_date")
        or meeting.get("date")
        or meeting.get("created_at")
        or meeting.get("timestamp")
    )

    if not date_value:

        return "Date not available"

    try:

        if isinstance(date_value, str):

            parsed_date = datetime.fromisoformat(
                date_value.replace("Z", "+00:00")
            )

            return parsed_date.strftime(
                "%d %B %Y, %I:%M %p"
            )

    except (ValueError, TypeError):

        pass

    return str(date_value)


def create_print_report(meeting):

    title = html.escape(
        str(meeting.get("title", "Untitled Meeting"))
    )

    summary = html.escape(
        str(meeting.get("summary") or "No summary available.")
    )

    transcript = html.escape(
        str(meeting.get("transcript") or "No transcript available.")
    )

    meeting_date = html.escape(
        get_meeting_date(meeting)
    )

    decisions = format_list(
        meeting.get("decisions")
    )

    action_items = format_list(
        meeting.get("action_items")
    )

    deadlines = format_list(
        meeting.get("deadlines")
    )

    # ---------------------------------------------
    # LOGO
    # ---------------------------------------------

    logo_html = ""

    if LOGO_PATH.exists():

        try:

            with open(LOGO_PATH, "rb") as logo_file:

                logo_data = base64.b64encode(
                    logo_file.read()
                ).decode("utf-8")

            logo_html = f"""
                <img
                    src="data:image/png;base64,{logo_data}"
                    class="university-logo"
                />
            """

        except Exception:

            logo_html = ""

    else:

        logo_html = """
            <div class="logo-placeholder">
                NorthCap University
            </div>
        """

    # ---------------------------------------------
    # LIST HTML
    # ---------------------------------------------

    def generate_list(items, empty_message):

        if items:

            return "".join(
                f"<li>{html.escape(str(item))}</li>"
                for item in items
            )

        return f"<li>{html.escape(empty_message)}</li>"

    decisions_html = generate_list(
        decisions,
        "No decisions recorded."
    )

    action_items_html = generate_list(
        action_items,
        "No action items recorded."
    )

    deadlines_html = generate_list(
        deadlines,
        "No deadlines recorded."
    )

    # ---------------------------------------------
    # PRINT DOCUMENT
    # ---------------------------------------------

    report_html = f"""

    <!DOCTYPE html>

    <html>

    <head>

        <meta charset="UTF-8">

        <style>

        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 0;
            background: white;
            color: #111827;
            font-family: Arial, Helvetica, sans-serif;
        }}

        .report-container {{
            background: white;
            padding: 35px;
            max-width: 900px;
            margin: auto;
        }}

        .header {{
            text-align: center;
            padding-bottom: 20px;
            border-bottom: 2px solid #1E3A8A;
            margin-bottom: 25px;
        }}

        .university-logo {{
            width: 170px;
            max-height: 130px;
            object-fit: contain;
            margin-bottom: 10px;
        }}

        .logo-placeholder {{
            font-size: 22px;
            font-weight: bold;
            color: #1E3A8A;
            margin-bottom: 10px;
        }}

        .university-name {{
            font-size: 21px;
            font-weight: bold;
            color: #1E3A8A;
            margin: 8px 0;
        }}

        .report-heading {{
            font-size: 25px;
            font-weight: bold;
            margin-top: 15px;
            color: #111827;
        }}

        .meeting-title {{
            font-size: 23px;
            font-weight: bold;
            margin-top: 30px;
            margin-bottom: 10px;
            overflow-wrap: anywhere;
        }}

        .meeting-date {{
            color: #4B5563;
            font-size: 14px;
            margin-bottom: 25px;
        }}

        .section {{
            margin-top: 25px;
        }}

        .section h2 {{
            font-size: 18px;
            color: #1E3A8A;
            border-bottom: 1px solid #D1D5DB;
            padding-bottom: 8px;
            margin-bottom: 12px;
        }}

        .summary {{
            font-size: 15px;
            line-height: 1.7;
            white-space: pre-wrap;
            overflow-wrap: anywhere;
        }}

        ul {{
            padding-left: 25px;
        }}

        li {{
            margin-bottom: 10px;
            font-size: 15px;
            line-height: 1.6;
            overflow-wrap: anywhere;
        }}

        .transcript {{
            font-size: 14px;
            line-height: 1.8;
            white-space: pre-wrap;
            overflow-wrap: anywhere;
        }}

        .footer {{
            margin-top: 40px;
            padding-top: 15px;
            border-top: 1px solid #D1D5DB;
            text-align: center;
            color: #6B7280;
            font-size: 12px;
        }}

        .print-button-container {{
            text-align: center;
            margin: 20px 0;
        }}

        .print-button {{
            background: #1E3A8A;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 8px;
            font-size: 15px;
            cursor: pointer;
        }}

        .print-button:hover {{
            background: #1D4ED8;
        }}

        @media print {{

            body {{
                background: white !important;
                color: black !important;
            }}

            .report-container {{
                width: 100%;
                max-width: none;
                margin: 0;
                padding: 10px;
            }}

            .print-button-container {{
                display: none !important;
            }}

            .header {{
                border-bottom: 2px solid black;
            }}

            .section h2 {{
                color: black;
            }}

            .meeting-title {{
                color: black;
            }}

            @page {{
                size: A4;
                margin: 15mm;
            }}

        }}

        </style>

    </head>

    <body>

        <div class="print-button-container">

            <button
                class="print-button"
                onclick="window.print()"
            >
                🖨️ Print Meeting Report
            </button>

        </div>

        <div class="report-container">

            <div class="header">

                {logo_html}

                <div class="university-name">
                    The NorthCap University
                </div>

                <div class="report-heading">
                    MeetMind AI
                </div>

                <div>
                    Meeting Report
                </div>

            </div>

            <div class="meeting-title">
                {title}
            </div>

            <div class="meeting-date">
                <strong>Meeting Date:</strong> {meeting_date}
            </div>

            <div class="section">

                <h2>AI Meeting Summary</h2>

                <div class="summary">
                    {summary}
                </div>

            </div>

            <div class="section">

                <h2>Key Decisions</h2>

                <ul>
                    {decisions_html}
                </ul>

            </div>

            <div class="section">

                <h2>Action Items</h2>

                <ul>
                    {action_items_html}
                </ul>

            </div>

            <div class="section">

                <h2>Deadlines</h2>

                <ul>
                    {deadlines_html}
                </ul>

            </div>

            <div class="section">

                <h2>Meeting Transcript</h2>

                <div class="transcript">
                    {transcript}
                </div>

            </div>

            <div class="footer">

                MeetMind AI | AI-Powered Meeting Assistant

                <br>

                The NorthCap University

            </div>

        </div>

    </body>

    </html>

    """

    return report_html


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown("# 🧠 MeetMind AI")

st.sidebar.caption("AI-Powered Meeting Assistant")

st.sidebar.divider()

st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "Navigate",
    [
        "Dashboard",
        "Upload Meeting",
        "Meeting History",
        "About"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

backend_status = check_backend()

if backend_status:

    st.sidebar.success("🟢 Backend Connected")

else:

    st.sidebar.error("🔴 Backend Disconnected")

st.sidebar.caption("Powered by Whisper AI & NLP")

# =====================================================
# FETCH DATA
# =====================================================

meetings = get_meetings() if backend_status else []

total_meetings = len(meetings)

# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.title("🧠 MeetMind AI Dashboard")

    st.write(
        "Welcome to your intelligent AI-powered meeting management system."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Meetings",
            total_meetings
        )

    with col2:

        st.metric(
            "AI Processing",
            "Whisper + NLP"
        )

    with col3:

        st.metric(
            "Backend Status",
            "Online" if backend_status else "Offline"
        )

    st.divider()

    st.subheader("📋 Recent Meetings")

    if meetings:

        for meeting in meetings[:5]:

            with st.container(border=True):

                title = meeting.get(
                    "title",
                    "Untitled Meeting"
                )

                meeting_id = meeting.get("id")

                summary = meeting.get(
                    "summary",
                    "No summary available."
                )

                st.markdown(f"### 🎤 {title}")

                st.caption(f"Meeting ID: {meeting_id}")

                st.write(summary)

                if st.button(
                    "View Details",
                    key=f"dashboard_{meeting_id}"
                ):

                    st.session_state.selected_meeting_id = meeting_id

                    st.info(
                        "Open Meeting History from the sidebar "
                        "to view this meeting."
                    )

    else:

        st.info(
            "No meetings available. Upload your first meeting recording!"
        )

    st.divider()

    st.subheader("🚀 Quick Actions")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            "🎙️ Upload meeting recordings "
            "and generate automatic transcripts."
        )

    with col2:

        st.info(
            "🧠 Extract summaries, decisions, "
            "action items and deadlines."
        )

# =====================================================
# UPLOAD MEETING
# =====================================================

elif page == "Upload Meeting":

    st.title("🎤 Upload Meeting")

    st.write(
        "Upload your meeting recording and let AI analyze it."
    )

    st.divider()

    meeting_title = st.text_input(
        "Meeting Title",
        placeholder="Enter meeting title"
    )

    uploaded_file = st.file_uploader(
        "Upload Audio Recording",
        type=["mp3", "wav", "m4a", "mpeg", "mp4", "webm"]
    )

    if uploaded_file:

        st.success(
            f"File Uploaded: {uploaded_file.name}"
        )

        st.audio(
            uploaded_file.getvalue(),
            format=uploaded_file.type
        )

    st.divider()

    if st.button(
        "🚀 Analyze Meeting",
        use_container_width=True
    ):

        if not backend_status:

            st.error(
                "Backend is not running. Start FastAPI first."
            )

        elif not meeting_title.strip():

            st.warning("Please enter a meeting title.")

        elif not uploaded_file:

            st.warning("Please upload an audio recording.")

        else:

            try:

                with st.spinner(
                    "AI is transcribing and analyzing your meeting..."
                ):

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type
                        )
                    }

                    data = {
                        "title": meeting_title
                    }

                    response = requests.post(
                        f"{API_BASE_URL}/meetings/analyze",
                        files=files,
                        data=data,
                        timeout=600
                    )

                    response.raise_for_status()

                    result = response.json()

                    st.session_state.current_meeting = result

                st.success(
                    "Meeting analyzed successfully!"
                )

            except requests.RequestException as error:

                st.error(
                    f"Meeting analysis failed: {error}"
                )

                result = None

            except ValueError:

                st.error(
                    "Backend returned an invalid response."
                )

                result = None

    # DISPLAY ANALYSIS

    result = st.session_state.current_meeting

    if result:

        st.divider()

        st.header("📊 Meeting Analysis")

        meeting_id = result.get("meeting_id")

        st.info(
            f"Meeting ID: {meeting_id}"
        )

        # TRANSCRIPT

        st.subheader("📝 Transcript")

        transcript = result.get(
            "transcript",
            "No transcript available."
        )

        st.text_area(
            "Full Transcription",
            value=transcript,
            height=180
        )

        # SUMMARY

        st.subheader("📌 AI Summary")

        summary = result.get(
            "summary",
            "No summary available."
        )

        st.markdown(
            f"""
            <div class="main-card">
                <p>{summary}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ACTION ITEMS

        col1, col2 = st.columns(2)

        with col1:

            show_list(
                "Action Items",
                result.get("action_items"),
                "📌"
            )

        with col2:

            show_list(
                "Decisions",
                result.get("decisions"),
                "✅"
            )

        # DEADLINES

        st.divider()

        show_list(
            "Deadlines",
            result.get("deadlines"),
            "📅"
        )

        st.success(
            "Your meeting has been processed successfully!"
        )

# =====================================================
# MEETING HISTORY
# =====================================================

elif page == "Meeting History":

    st.title("📚 Meeting History")

    st.write(
        "View all previously analyzed meetings."
    )

    st.divider()

    if not backend_status:

        st.error("Backend connection unavailable.")

    elif not meetings:

        st.info("No meeting history available.")

    else:

        st.metric(
            "Total Saved Meetings",
            len(meetings)
        )

        meeting_options = {
            f"{meeting.get('title', 'Untitled')} "
            f"(ID: {meeting.get('id')})": meeting.get("id")
            for meeting in meetings
        }

        selected_label = st.selectbox(
            "Select Meeting",
            list(meeting_options.keys())
        )

        selected_id = meeting_options[selected_label]

        if st.button(
            "🔍 View Meeting Details",
            use_container_width=True
        ):

            st.session_state.selected_meeting_id = selected_id

        if st.session_state.selected_meeting_id is not None:

            meeting = get_meeting_details(
                st.session_state.selected_meeting_id
            )

            if meeting:

                st.divider()

                st.header(
                    f"🎤 {meeting.get('title', 'Meeting Details')}"
                )

                st.caption(
                    f"Meeting ID: {meeting.get('id')}"
                )

                st.subheader("📝 Transcript")

                st.text_area(
                    "Full Transcript",
                    value=meeting.get("transcript") or "",
                    height=180,
                    disabled=True
                )

                st.subheader("📌 AI Summary")

                st.write(
                    meeting.get(
                        "summary",
                        "No summary available."
                    )
                )

                col1, col2 = st.columns(2)

                with col1:

                    show_list(
                        "Action Items",
                        meeting.get("action_items"),
                        "📌"
                    )

                with col2:

                    show_list(
                        "Decisions",
                        meeting.get("decisions"),
                        "✅"
                    )

                st.divider()

                show_list(
                    "Deadlines",
                    meeting.get("deadlines"),
                    "📅"
                )

                # ---------------------------------
                # PRINT REPORT
                # ---------------------------------

                st.divider()

                st.subheader("🖨️ Meeting Report")

                st.caption(
                    "Generate a clean printable report "
                    "containing the meeting details."
                )

                print_html = create_print_report(meeting)

                components.html(
                    print_html,
                    height=300,
                    scrolling=True
                )

# =====================================================
# ABOUT
# =====================================================

elif page == "About":

    st.title("🧠 About MeetMind AI")

    st.write(
        "MeetMind AI is an intelligent meeting management "
        "application that automates meeting transcription "
        "and analysis."
    )

    st.divider()

    st.subheader("🚀 Key Features")

    features = [
        "Automatic Audio Transcription",
        "AI-Powered Meeting Summarization",
        "Action Item Extraction",
        "Decision Identification",
        "Deadline Extraction",
        "Meeting History Management",
        "SQLite Database Integration",
        "Dark and Light Theme"
    ]

    for feature in features:

        st.markdown(f"✅ {feature}")

    st.divider()

    st.subheader("⚙️ Technology Stack")

    technologies = {
        "Frontend": "Streamlit",
        "Backend": "FastAPI",
        "Programming Language": "Python",
        "Speech Recognition": "OpenAI Whisper",
        "AI Summarization": "Hugging Face Transformers",
        "Database": "SQLite",
        "API Communication": "REST API"
    }

    for key, value in technologies.items():

        st.markdown(
            f"**{key}:** {value}"
        )

    st.divider()

    st.markdown(
        """
        ### 💡 Our Goal

        To make meetings more productive by automatically
        converting conversations into meaningful insights,
        tasks, decisions and deadlines.

        **MeetMind AI – Smart Meetings, Smarter Decisions.**
        """
    )

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    "<center>🧠 MeetMind AI | AI-Powered Meeting Assistant</center>",
    unsafe_allow_html=True
)