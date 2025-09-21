# backend/app/utils.py
import datetime

def format_action_item(task: str, person: str = None, deadline: str = None) -> str:
    """
    Format action items in a clean, human-readable way.
    """
    item = f"- {task}"
    if person:
        item += f" (Owner: {person})"
    if deadline:
        try:
            # Try parsing date
            parsed_date = datetime.datetime.strptime(deadline, "%Y-%m-%d")
            item += f", Deadline: {parsed_date.strftime('%d %b %Y')}"
        except Exception:
            item += f", Deadline: {deadline}"
    return item

def clean_transcript(text: str) -> str:
    """
    Clean transcript by stripping spaces and removing filler words (basic).
    """
    fillers = ["um", "uh", "you know", "like", "so", "actually"]
    for f in fillers:
        text = text.replace(f, "")
    return " ".join(text.split())
