"""Small UTF-8 file inspector."""
def inspect_text(text):
    return {"lines": len(text.splitlines()), "words": len(text.split())}
