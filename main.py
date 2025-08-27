from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("AI sticky notes")

notes_files = os.path.join(os.path.dirname(__file__), "notes.txt")

def ensure_file():
    if not os.path.exists(notes_files):
        with open(notes_files, "w") as f:
            f.write("")

@mcp.tool()
def add_note(message: str) -> str:
    """
    Append a new note to the sticky note file.

    arges: message: The note to be added.
    return: Confirmation message.
    """
    ensure_file()
    with open(notes_files, "a") as f:
        f.write(message + "\n")
    return "Note added."

@mcp.tool()
def read_notes() -> str:
    """
    Read all notes from the sticky note file.

    return: All notes as a single string.
    """
    ensure_file()
    with open(notes_files, "r") as f:
        notes = f.read().strip()
    return notes if notes else "No notes available."

@mcp.resource("notes://latest")
def latest_note() -> str:
    """
    Get the latest note from the sticky note file.

    return: The latest note.
    """
    ensure_file()
    with open(notes_files, "r") as f:
        notes = f.readlines()
    return notes[-1].strip() if notes else "No notes available."

@mcp.prompt()
def notes_summary() -> str:
    """
    Summarize the notes in the sticky note file.

    return: A summary of the notes.
    """
    ensure_file()
    with open(notes_files, "r") as f:
        notes = f.read().strip()
    if not notes:
        return "No notes available."
    return f"Summarize the content notes: {notes}"