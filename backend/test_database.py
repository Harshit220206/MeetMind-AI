from backend.database import (
    initialize_database,
    save_meeting,
    get_all_meetings,
    get_meeting_by_id
)

# Initialize database
initialize_database()

# Sample meeting data
title = "MeetMind AI Project Discussion"

transcript = """
Rahul will complete the frontend by Friday.
Aman will develop the backend by Monday.
The team decided to use Python and FastAPI.
The next meeting will be held on Wednesday.
"""

summary = """
The team discussed the MeetMind AI project.
Frontend and backend responsibilities were assigned.
Python and FastAPI were selected.
"""

# Save meeting
meeting_id = save_meeting(
    title,
    transcript,
    summary
)

print("\nMeeting Saved Successfully!")
print("Meeting ID:", meeting_id)

# Retrieve specific meeting
meeting = get_meeting_by_id(meeting_id)

print("\nMeeting Details:")
print(meeting)

# Retrieve all meetings
meetings = get_all_meetings()

print("\nTotal Meetings:", len(meetings))

for item in meetings:
    print(item["id"], "-", item["title"])