from pathlib import Path

from mcp.server.mcpserver import MCPServer


mcp = MCPServer("LocalNotes")
notes_path = Path(__file__).with_name("notes.txt")


@mcp.tool()
def add_note_to_file(content: str) -> str:
    """Append content to the user's local notes."""
    try:
        with notes_path.open("a", encoding="utf-8") as notes_file:
            notes_file.write(content.rstrip() + "\n")
        return f"Content appended to {notes_path.name}."
    except OSError as error:
        return f"Error appending to file {notes_path.name}: {error}"


@mcp.tool()
def read_notes() -> str:
    """Read the contents of the user's local notes."""
    try:
        return notes_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return "No notes file found."
    except OSError as error:
        return f"Error reading file {notes_path.name}: {error}"


if __name__ == "__main__":
    mcp.run()