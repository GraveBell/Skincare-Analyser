import tkinter as tk
from tkinter import messagebox
import Analyser1 as analyzer  

_answers = {}
_current_question = 0
_root = None


_questions = [
    ("What is your skin type?", ["Dry", "Oily", "Combination", "Normal"]),
    ("What is your main concern?", ["Acne", "Dullness", "Aging", "Sensitivity", "None"]),
    ("What is your budget range?", ["Low", "Mid", "Premium"]),
    ("Do you prefer fragrance in products?", ["Yes", "No"])
]

_question_label = None
_buttons_frame = None
_output_label = None

def setup_gui(root):
    global _root, _question_label, _buttons_frame, _output_label, _current_question, _answers
    _root = root
    _root.title("🧴 Smart Skincare Analyzer")
    _root.geometry("540x460")
    _root.configure(bg="#f3f2ef")

    _answers = {}
    _current_question = 0

    title = tk.Label(root, text="✨ Smart Skincare Analyzer ✨",
                     font=("Helvetica", 18, "bold"), bg="#f3f2ef")
    title.pack(pady=10)

    _question_label = tk.Label(root, text="", font=("Helvetica", 13), bg="#f3f2ef")
    _question_label.pack(pady=10)

    _buttons_frame = tk.Frame(root, bg="#f3f2ef")
    _buttons_frame.pack()

    _output_label = tk.Label(root, text="", wraplength=480, bg="#f3f2ef", font=("Helvetica", 11))
    _output_label.pack(pady=15)

    tk.Button(root, text="Restart Survey", command=restart_survey, bg="#ffd54f").pack(pady=6)

    next_question()

def clear_buttons():
    for w in _buttons_frame.winfo_children():
        w.destroy()

def next_question():
    global _current_question
    clear_buttons()
    if _current_question < len(_questions):
        q_text, options = _questions[_current_question]
        _question_label.config(text=q_text)
        for opt in options:
            btn = tk.Button(_buttons_frame, text=opt, width=18,
                            command=lambda o=opt: save_answer(o))
            btn.pack(pady=5)
    else:
        show_results()

def save_answer(answer):
    global _current_question
    q_text = _questions[_current_question][0]
    _answers[q_text] = answer
    _current_question += 1
    next_question()

def show_results():
    skin_type = _answers.get("What is your skin type?", "").lower()
    concern = _answers.get("What is your main concern?", "").lower()
    budget = _answers.get("What is your budget range?", "").lower()
    fragrance_pref = _answers.get("Do you prefer fragrance in products?", "").lower()

    analyzer.analyze_skin(skin_type, concern, budget, fragrance_pref)
    results = analyzer.get_recommendations()

    if results:
        text = "Recommended Products:\n\n" + "\n".join(results)
    else:
        text = "No perfect matches found. Try adjusting your preferences."

    _output_label.config(text=text)
    messagebox.showinfo("Your Skincare Suggestions", text)

def restart_survey():
    global _current_question, _answers
    _answers = {}
    _current_question = 0
    _output_label.config(text="")
    next_question()
