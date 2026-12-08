MeetMind AI – AI-Powered Meeting Management System

MeetMind AI is an AI-powered meeting management system designed to automate meeting transcription, summarization, and information extraction. It converts meeting audio recordings into meaningful insights, helping users save time and manage meetings more efficiently.

The system uses OpenAI Whisper for speech-to-text conversion and Natural Language Processing (NLP) for analysing meeting transcripts and generating useful information such as summaries, action items, decisions, and deadlines.

⸻

1. Project Introduction

MeetMind AI aims to simplify meeting management by reducing the manual effort required to prepare meeting notes and track important discussions.

Users can upload meeting audio recordings, which are automatically converted into text and analysed using AI technologies.

The application provides structured meeting information, including:

* Complete meeting transcripts.
* AI-generated meeting summaries.
* Important decisions.
* Action items and assigned tasks.
* Meeting deadlines.
* Previously saved meeting records.

⸻

2. Project Objectives

1. Automatic Transcription: Convert meeting audio recordings into text using speech recognition technology.
2. AI-Powered Summarization: Generate concise summaries of lengthy meeting conversations.
3. Action Item Extraction: Identify important tasks discussed during meetings.
4. Decision Identification: Extract key decisions made during discussions.
5. Deadline Extraction: Identify important deadlines and time-related commitments.
6. Meeting Management: Store and retrieve previously analysed meetings.
7. Time Efficiency: Reduce manual effort involved in preparing meeting documentation.
8. User-Friendly Interface: Provide a simple and interactive platform for managing meeting information.

⸻

3. Key Features

Audio Upload

* Upload meeting recordings in supported audio formats.
* Enter a custom meeting title.
* Preview uploaded recordings.

Automatic Transcription

* Convert spoken conversations into text.
* Generate meeting transcripts using OpenAI Whisper.

AI Meeting Summarization

* Generate concise meeting summaries.
* Convert lengthy discussions into meaningful information.

Action Item Extraction

* Identify tasks discussed during meetings.
* Present important action items in a structured format.

Decision Identification

* Extract important decisions made during meetings.
* Display key discussion outcomes.

Deadline Extraction

* Identify deadlines mentioned in meeting conversations.
* Organize important time-related information.

Meeting History

* Save and retrieve previously analysed meetings.
* View complete meeting information whenever required.

Interactive Dashboard

* Display total meeting statistics.
* Show recent meetings.
* Provide backend connection status.
* Support Dark Mode and Light Mode.

Meeting Report

* Generate structured meeting reports.
* Include meeting summaries, decisions, action items, deadlines, and transcripts.
* Support the NorthCap University logo in the report layout.

⸻

4. Technology Stack

Technology / Library	Purpose
Python	Main programming language
Streamlit	Frontend development
FastAPI	Backend API development
OpenAI Whisper	Speech-to-text transcription
Hugging Face Transformers	NLP and AI summarization
SQLite	Database management
Requests	Frontend-backend communication
Uvicorn	Running the FastAPI server
FFmpeg	Audio processing
JSON	Structured data exchange
HTML	Meeting report structure
CSS	Interface and report styling

⸻

5. Project Architecture

MeetMind AI follows a Frontend-Backend architecture.

The frontend communicates with the backend through REST APIs.

System Workflow

1. The user uploads an audio recording through the Streamlit frontend.
2. The frontend sends the audio file and meeting title to the FastAPI backend.
3. The backend receives and processes the uploaded audio.
4. OpenAI Whisper converts the audio into a text transcript.
5. The transcript is processed through the NLP and summarization pipeline.
6. The system generates a meeting summary and extracts action items, decisions, and deadlines.
7. The processed meeting information is stored in the SQLite database.
8. The backend returns the results to the frontend.
9. The frontend displays the processed meeting information to the user.

Architecture Diagram

              USER
                |
                v
       STREAMLIT FRONTEND
                |
          Audio Upload
                |
                v
         FASTAPI BACKEND
                |
                v
        AUDIO PROCESSING
                |
                v
        OPENAI WHISPER
                |
                v
          TRANSCRIPT
                |
                v
        NLP PROCESSING
                |
                v
       AI SUMMARIZATION
                |
                v
      INFORMATION EXTRACTION
                |
        +-------+-------+
        |       |       |
        v       v       v
     ACTION  DECISIONS DEADLINES
     ITEMS
        |       |       |
        +-------+-------+
                |
                v
         SQLITE DATABASE
                |
                v
         BACKEND RESPONSE
                |
                v
       STREAMLIT FRONTEND
                |
                v
          USER RESULTS

Frontend

The frontend is developed using Streamlit.

It provides:

* Dashboard.
* Audio upload interface.
* Meeting analysis results.
* Meeting history.
* About section.
* Dark and Light themes.

Backend

The backend is developed using FastAPI.

It handles:

* Audio upload requests.
* Speech-to-text processing.
* NLP-based analysis.
* Meeting summarization.
* Information extraction.
* Database operations.
* API responses.

Database

SQLite is used to store meeting records and their associated information, allowing users to retrieve previously analysed meetings.

⸻

6. Project Structure

MeetMind-AI/
│
├── backend/
│   ├── api/
│   ├── models/
│   ├── services/
│   │   ├── summarization_service.py
│   │   └── transcription_service.py
│   │
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   └── test_database.py
│
├── frontend/
│   ├── app.py
│   └── ncu_logo.png
│
├── reports/
├── tests/
├── uploads/
│
├── requirements.txt
├── .gitignore
└── README.md

⸻

7. Installation Instructions

Follow these steps to run MeetMind AI locally.

Prerequisites

Make sure the following are installed:

* Python 3.11
* Git
* FFmpeg
* Visual Studio Code (recommended)

Step 1: Clone the Repository

git clone https://github.com/Harshit220206/MeetMind-AI.git

Step 2: Navigate to the Project Directory

cd MeetMind-AI

Step 3: Create a Virtual Environment

python3 -m venv venv

Step 4: Activate the Virtual Environment

For macOS/Linux:

source venv/bin/activate

For Windows:

venv\Scripts\activate

Step 5: Install Dependencies

pip install -r requirements.txt

Step 6: Install FFmpeg

For macOS using Homebrew:

brew install ffmpeg

For Ubuntu:

sudo apt install ffmpeg

For Windows, install FFmpeg and configure it in the system PATH.

⸻

8. How to Run Frontend and Backend

MeetMind AI requires the frontend and backend to run separately.

Step 1: Start the Backend

Open the first terminal and navigate to the project directory.

Activate the virtual environment:

source venv/bin/activate

Start the FastAPI server:

uvicorn backend.main:app --reload

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

Step 2: Start the Frontend

Open a second terminal.

Navigate to the project directory and activate the virtual environment:

source venv/bin/activate

Run the Streamlit application:

streamlit run frontend/app.py

Frontend URL:

http://localhost:8501

Step 3: Use the Application

1. Open the MeetMind AI dashboard.
2. Navigate to Upload Meeting.
3. Enter the meeting title.
4. Upload an audio recording.
5. Click Analyze Meeting.
6. Wait for AI processing to complete.
7. View the generated transcript and summary.
8. Review action items, decisions, and deadlines.
9. Access previous meetings through Meeting History.

⸻

9. GitHub Repository Information

Project Name: MeetMind AI

Developer: Harshit Chauhan

University: The NorthCap University

Repository Name: MeetMind-AI

GitHub Repository:

https://github.com/Harshit220206/MeetMind-AI

The repository contains the project’s source code, frontend, backend, logo, dependency information, and configuration files.

⸻

Project Vision

Our vision is to make meetings smarter and more productive by using Artificial Intelligence and Natural Language Processing to transform conversations into meaningful information.

MeetMind AI – Smart Meetings, Smarter Decisions.
