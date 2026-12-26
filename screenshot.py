import io

from mcp.server.mcpserver import Image, MCPServer


mcp = MCPServer("Screenshot Demo")


@mcp.tool()
def capture_screenshot() -> Image | str:
    """
    Capture and return a screenshot of the current screen.
    """
    try:
        import pyautogui
    except ModuleNotFoundError as error:
        return f"Cannot capture a screenshot because pyautogui is unavailable: {error}"

    buffer = io.BytesIO()

    screenshot = pyautogui.screenshot()
    screenshot.convert("RGB").save(buffer, format="JPEG", quality=60, optimize=True)
    return Image(data=buffer.getvalue(), format="jpeg")


if __name__ == "__main__":
    mcp.run()

