import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

# Supported languages
LANGUAGES = {
    'English': 'en',
    'Hindi': 'hi',
    'French': 'fr',
    'Spanish': 'es',
    'German': 'de',
    'Chinese (Simplified)': 'zh-CN',
    'Japanese': 'ja',
    'Arabic': 'ar',
    'Russian': 'ru',
    'Portuguese': 'pt',
    'Marathi': 'mr',
    'Bengali': 'bn',
    'Tamil': 'ta',
    'Pakistani Urdu': 'ur',
}

# Function to translate
def translate_text():
    input_text = text_input.get("1.0", tk.END).strip()
    target_language = LANGUAGES.get(language_combo.get(), 'en')
    if input_text:
        try:
            translated = GoogleTranslator(source='auto', target=target_language).translate(input_text)
            text_output.config(state='normal')
            text_output.delete("1.0", tk.END)
            text_output.insert(tk.END, translated.center(100))  # Visually centered
            text_output.tag_configure("center", justify='center')
            text_output.tag_add("center", "1.0", "end")
            text_output.config(state='disabled')
        except Exception as e:
            text_output.config(state='normal')
            text_output.delete("1.0", tk.END)
            text_output.insert(tk.END, f"Error: {str(e)}")
            text_output.config(state='disabled')

def copy_output():
    app.clipboard_clear()
    app.clipboard_append(text_output.get("1.0", tk.END).strip())

def clear_text():
    text_input.delete("1.0", tk.END)
    text_output.config(state='normal')
    text_output.delete("1.0", tk.END)
    text_output.config(state='disabled')

# Main GUI setup
app = tk.Tk()
app.title("Elegant Language Translator")
app.geometry("700x520")
app.configure(bg="#f2f2f7")
app.resizable(True, True)

# Make it responsive
app.grid_rowconfigure(1, weight=1)
app.grid_rowconfigure(5, weight=1)
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

# Styling
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#f2f2f7", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 10), padding=6)
style.configure("TCombobox", font=("Segoe UI", 10), padding=4)

# Input label
ttk.Label(app, text="Enter Text:").grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w", columnspan=2)

# Input text
text_input = tk.Text(app, height=6, wrap="word", font=("Segoe UI", 10), bg="#ffffff", relief="groove", bd=2)
text_input.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 10), sticky="nsew")

# Language selector
ttk.Label(app, text="Translate To:").grid(row=2, column=0, padx=20, pady=(5, 5), sticky="w")
language_combo = ttk.Combobox(app, values=list(LANGUAGES.keys()), state="readonly", width=30)
language_combo.current(0)
language_combo.grid(row=2, column=0, padx=20, pady=(5, 10), sticky="e")

# Translate button
translate_btn = ttk.Button(app, text="Translate", command=translate_text)
translate_btn.grid(row=2, column=1, padx=20, pady=(5, 10), sticky="w")

# Output label
ttk.Label(app, text="Translated Output:").grid(row=3, column=0, padx=20, pady=(10, 5), sticky="w", columnspan=2)

# Output text
text_output = tk.Text(app, height=6, wrap="word", font=("Segoe UI", 10), bg="#ffffff", relief="groove", bd=2, state='disabled')
text_output.grid(row=4, column=0, columnspan=2, padx=20, pady=(0, 10), sticky="nsew")

# Buttons
button_frame = tk.Frame(app, bg="#f2f2f7")
button_frame.grid(row=6, column=0, columnspan=2, pady=10)

ttk.Button(button_frame, text="Copy Output", command=copy_output).pack(side="left", padx=10)
ttk.Button(button_frame, text="Clear", command=clear_text).pack(side="left", padx=10)

# Run the GUI
app.mainloop()
