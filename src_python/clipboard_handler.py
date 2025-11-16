import pyperclip

def reverse_text():
    text = pyperclip.paste()
    if text:
        pyperclip.copy(text[::-1])

def to_uppercase():
    text = pyperclip.paste()
    if text:
        pyperclip.copy(text.upper())

def to_lowercase():
    text = pyperclip.paste()
    if text:
        pyperclip.copy(text.lower())

def capitalize_text():
    text = pyperclip.paste()
    if text:
        pyperclip.copy(text.capitalize())

def title_case_text():
    text = pyperclip.paste()
    if text:
        pyperclip.copy(text.title())

def remove_formatting():
    text = pyperclip.paste()
    if text:
        pyperclip.copy(text)

def clear_clipboard():
    pyperclip.copy("")
