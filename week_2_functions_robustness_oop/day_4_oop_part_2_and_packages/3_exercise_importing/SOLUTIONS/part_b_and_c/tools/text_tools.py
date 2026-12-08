"""Small text helpers."""


def shout(text):
    """Return the text in capital letters with an exclamation mark."""
    return text.upper() + "!"


def initials(full_name):
    """Return the initials of a name, for example 'Ada Lovelace' -> 'A.L.'."""
    result = ""
    for word in full_name.split():
        result = result + word[0].upper() + "."
    return result
