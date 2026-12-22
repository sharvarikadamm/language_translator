import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# --- Language setup ---
def get_supported_languages():
    lang_dict = GoogleTranslator(source='auto', target='en').get_supported_languages(as_dict=True)
    return {k.lower(): v for k, v in sorted(lang_dict.items())}

supported_languages = get_supported_languages()
language_names = list(supported_languages.keys())

# --- Translation ---
def translate_text():
    input_text = text_input.get("1.0", tk.END).strip()
    selected_language = language_combo.get().lower()

    if not input_text:
        show_warning("Please enter some text.")
        return

    if selected_language not in supported_languages:
        show_warning("Please select a valid language.")
        return

    try:
        lang_code = supported_languages[selected_language]
        translator = GoogleTranslator(source='auto', target=lang_code)
        translated = translator.translate(input_text)

        # Try to get pronunciation (text) if available
        pronunciation = "Pronunciation not available for this language."

        # Try fetching a phonetic representation for some languages
        if selected_language in ["english", "hindi", "french", "spanish"]:
            try:
                pronunciation = translator.pronounce(translated)  # Fetch pronunciation if available
            except Exception as e:
                pronunciation = "Pronunciation error: " + str(e)

        # Display results
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, translated)
        pronunciation_label.config(text=f"🗣 Pronunciation (text format): {pronunciation}")

    except Exception as e:
        show_error(f"Translation failed:\n{str(e)}")

def clear_text():
    text_input.delete("1.0", tk.END)
    text_output.delete("1.0", tk.END)
    pronunciation_label.config(text="")

def copy_output():
    output = text_output.get("1.0", tk.END).strip()
    if output:
        root.clipboard_clear()
        root.clipboard_append(output)
        show_info("Translated text copied to clipboard.")

# --- Messagebox helpers ---
def show_warning(msg): messagebox.showwarning("Warning", msg)
def show_error(msg): messagebox.showerror("Error", msg)
def show_info(msg): messagebox.showinfo("Info", msg)

# --- GUI Setup ---
root = tk.Tk()
root.title("🌍 Language Translator with Pronunciation")
root.geometry("800x620")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# --- Styling ---
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#1e1e1e", foreground="white", font=("Segoe UI", 12))
style.configure("TButton", background="#3a3a3a", foreground="white", font=("Segoe UI", 10), padding=6)
style.map("TButton", background=[("active", "#5a5a5a")])
style.configure("TCombobox", fieldbackground="#2c2c2c", background="#2c2c2c", foreground="white", arrowcolor="white")
style.map("TCombobox", fieldbackground=[("readonly", "#2c2c2c")], background=[("readonly", "#2c2c2c")])

# --- Widgets ---
def build_ui():
    ttk.Label(root, text="🌐 Multi-Language Translator", font=("Segoe UI", 18, "bold")).pack(pady=15)

    ttk.Label(root, text="Enter text to translate:").pack(pady=(5, 2))
    global text_input
    text_input = tk.Text(root, height=5, width=90, font=("Segoe UI", 10),
                         bg="#2c2c2c", fg="white", insertbackground="white", wrap="word")
    text_input.pack(pady=5)

    ttk.Label(root, text="Select target language:").pack(pady=(10, 2))
    global language_combo
    combo_frame = tk.Frame(root, bg="#1e1e1e")
    combo_frame.pack(pady=5)
    language_combo = ttk.Combobox(combo_frame, values=language_names, state='readonly',
                                  width=45, font=("Segoe UI", 10))
    language_combo.set("hindi")
    language_combo.pack()

    # Buttons
    button_frame = tk.Frame(root, bg="#1e1e1e")
    button_frame.pack(pady=15)
    ttk.Button(button_frame, text="Translate", command=translate_text).grid(row=0, column=0, padx=10)
    ttk.Button(button_frame, text="Clear", command=clear_text).grid(row=0, column=1, padx=10)
    ttk.Button(button_frame, text="Copy", command=copy_output).grid(row=0, column=2, padx=10)

    # Output
    ttk.Label(root, text="Translated text:").pack(pady=(10, 2))
    global text_output
    text_output = tk.Text(root, height=5, width=90, font=("Segoe UI", 10),
                          bg="#2c2c2c", fg="white", insertbackground="white", wrap="word")
    text_output.pack(pady=5)

    global pronunciation_label
    pronunciation_label = ttk.Label(root, text="", font=("Segoe UI", 11, "italic"), foreground="#b0c4de")
    pronunciation_label.pack(pady=(5, 10))

# Build the UI and run
build_ui()
root.mainloop()
