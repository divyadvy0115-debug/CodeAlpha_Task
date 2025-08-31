import tkinter as tk 
from tkinter import Tk   
from googletrans import Translator, LANGUAGES
from tkinter import Frame
from tkinter import StringVar
from tkinter import Label
from tkinter import OptionMenu
from tkinter import Button
from tkinter import Text

# Initialize translator
translator = Translator()

# Create main window
window = Tk()
window.title("Language Translator")
window.geometry("500x400")
window.resizable(False, False)

# Function to perform translation
def translate_text():
    input_text = input_box.get("1.0",tk.END).strip()
    src_lang = src_lang_var.get()
    dest_lang = dest_lang_var.get()

    if input_text:
        # Convert language names to language codes
        src_code = lang_map[src_lang]
        dest_code = lang_map[dest_lang]

        # Translate the text
        translated = translator.translate(input_text, src=src_code, dest=dest_code)
        output_box.delete("1.0", END)
        output_box.insert(END, translated.text)

# Language options
lang_map = {v.title(): k for k, v in LANGUAGES.items()}
language_list = sorted(lang_map.keys())

# UI Elements
Label(window, text="Enter text:", font=("Arial", 12)).pack(pady=5)
input_box = Text(window, height=5, width=50)
input_box.pack(pady=5)

# Language selection
frame = Frame(window)
frame.pack(pady=10)

src_lang_var = StringVar()
src_lang_var.set("English")
Label(frame, text="From:").grid(row=0, column=0, padx=5)
src_menu = OptionMenu(frame, src_lang_var, *language_list)
src_menu.grid(row=0, column=1, padx=5)

dest_lang_var = StringVar()
dest_lang_var.set("Hindi")
Label(frame, text="To:").grid(row=0, column=2, padx=5)
dest_menu = OptionMenu(frame, dest_lang_var, *language_list)
dest_menu.grid(row=0, column=3, padx=5)

# Translate button
Button(window, text="Translate", command=translate_text, bg="#4CAF50", fg="white", font=("Arial", 12)).pack(pady=10)

# Output
Label(window, text="Translated text:", font=("Arial", 12)).pack(pady=5)
output_box = Text(window, height=5, width=50)
output_box.pack(pady=5)

# Run the GUI
window.mainloop()
