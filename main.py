import tkinter as tk
from tkinter import messagebox,filedialog
from database import login_user, register_user

 # Colors
BG = "#0B1220"
CARD = "#172338"
CYAN = "#00D4FF"
WHITE = "#FFFFFF"
GREY = "#AAB7C4"


 # Main Window
root = tk.Tk()
root.title("CareerMind AI")
root.geometry("950x600")
root.configure(bg=BG)


 # Registration
def open_registration():
    reg = tk.Toplevel(root)
    reg.title("Create Account")
    reg.geometry("450x500")
    reg.configure(bg=BG)

    tk.Label(
        reg, text="Create Account",
        font=("Arial", 24, "bold"),
        bg=BG, fg=CYAN
    ).pack(pady=25)

    entries = {}

    for label in ["Name", "Email", "Password", "Confirm Password"]:
        tk.Label(
            reg, text=label,
            bg=BG, fg=WHITE,
            font=("Arial", 12)
        ).pack(pady=5)

        entry = tk.Entry(
            reg, width=32,
            font=("Arial", 12),
            show="*" if "Password" in label else ""
        )
        entry.pack(pady=5)
        entries[label] = entry

    def register():
        name = entries["Name"].get().strip()
        email = entries["Email"].get().strip()
        password = entries["Password"].get()
        confirm = entries["Confirm Password"].get()

        if not all([name, email, password, confirm]):
            messagebox.showerror("Error", "Please fill all fields.")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        if register_user(name, email, password):
            messagebox.showinfo("Success", "Registration successful!")
            reg.destroy()
        else:
            messagebox.showerror("Error", "Email already registered.")

    tk.Button(
        reg, text="Register",
        command=register,
        bg=CYAN, fg=BG,
        font=("Arial", 12, "bold"),
        width=20
    ).pack(pady=25)


 # Career Recommendation
def career_recommendation():
    win = tk.Toplevel(root)
    win.title("Career Recommendation")
    win.geometry("500x400")
    win.configure(bg=BG)

    tk.Label(
        win, text="Choose Your Interest",
        font=("Arial", 20, "bold"),
        bg=BG, fg=CYAN
    ).pack(pady=30)

    choice = tk.StringVar(value="Java")

    options = [
        "Java",
        "Python",
        "Web Development",
        "Data Science",
        "Artificial Intelligence"
    ]

    tk.OptionMenu(win, choice, *options).pack(pady=20)

    def recommend():
        careers = {
            "Java": "Java Developer",
            "Python": "Python Developer",
            "Web Development": "Web Developer",
            "Data Science": "Data Analyst",
            "Artificial Intelligence": "AI/ML Engineer"
        }

        result = careers[choice.get()]

        messagebox.showinfo(
            "Career Recommendation",
            f"Recommended Career: {result}"
        )

    tk.Button(
        win, text="Get Recommendation",
        command=recommend,
        bg=CYAN, fg=BG,
        font=("Arial", 12, "bold")
    ).pack(pady=25)


 # Skill Assessment
def skill_assessment():
    win = tk.Toplevel(root)
    win.title("Skill Assessment")
    win.geometry("650x500")
    win.configure(bg=BG)
    win.resizable(False, False)

    questions = [
        ("Which language is used for Android development?",
         ["HTML", "Java", "CSS", "SQL"], 1),
        ("Which keyword creates a class in Python?",
         ["function", "define", "class", "create"], 2),
        ("What does CPU stand for?",
         ["Central Processing Unit", "Computer Personal Unit",
          "Central Program Utility", "Control Processing User"], 0),
        ("Which data structure follows FIFO?",
         ["Stack", "Queue", "Tree", "Graph"], 1),
        ("Which language is used for web page structure?",
         ["Python", "Java", "HTML", "C++"], 2)
    ]

    answers = [-1] * 5
    current = [0]
    selected = tk.IntVar(value=-1)

    tk.Label(
        win, text="Skill Assessment Quiz",
        font=("Arial", 22, "bold"),
        bg=BG, fg=CYAN
    ).pack(pady=12)

    progress = tk.Label(
        win, bg=BG, fg=WHITE,
        font=("Arial", 12)
    )
    progress.pack(pady=5)

    # Buttons at the top
    button_frame = tk.Frame(win, bg=BG)
    button_frame.pack(pady=10)

    question_label = tk.Label(
        win, bg=CARD, fg=WHITE,
        font=("Arial", 13, "bold"),
        wraplength=550, pady=20
    )
    question_label.pack(fill="x", padx=20, pady=12)

    options_frame = tk.Frame(win, bg=BG)
    options_frame.pack(pady=5)

    def show_question():
        i = current[0]
        question, options, correct = questions[i]

        progress.config(text=f"Question {i+1} of 5")
        question_label.config(text=question)
        selected.set(answers[i])

        for widget in options_frame.winfo_children():
            widget.destroy()

        for j, option in enumerate(options):
            tk.Radiobutton(
                options_frame,
                text=option,
                variable=selected,
                value=j,
                bg=BG,
                fg=WHITE,
                selectcolor=CARD,
                activebackground=BG,
                font=("Arial", 12)
            ).pack(anchor="w", pady=4)

        previous_btn.config(
            state="normal" if i > 0 else "disabled"
        )
        next_btn.config(
            text="Submit" if i == 4 else "Next"
        )

    def next_question():
        answers[current[0]] = selected.get()

        if answers[current[0]] == -1:
            messagebox.showwarning(
                "Select Answer",
                "Please select an answer first."
            )
            return

        if current[0] < 4:
            current[0] += 1
            show_question()
        else:
            score = sum(
                answers[i] == questions[i][2]
                for i in range(5)
            )

            messagebox.showinfo(
                "Assessment Result",
                f"Your Score: {score}/5\n"
                f"Percentage: {score * 20}%"
            )
            win.destroy()

    def previous_question():
        answers[current[0]] = selected.get()
        current[0] -= 1
        show_question()

    previous_btn = tk.Button(
        button_frame,
        text="Previous",
        command=previous_question,
        bg=CARD, fg=WHITE,
        font=("Arial", 11, "bold"),
        width=12
    )
    previous_btn.pack(side="left", padx=10)

    next_btn = tk.Button(
        button_frame,
        text="Next",
        command=next_question,
        bg=CYAN, fg=BG,
        font=("Arial", 11, "bold"),
        width=15
    )
    next_btn.pack(side="left", padx=10)

    show_question()

    # Resume Builder
def resume_builder():

    win = tk.Toplevel(root)
    win.title("CareerMind AI - Resume Builder")
    win.geometry("700x650")
    win.configure(bg=BG)

    entries = {}

    tk.Label(
        win,
        text="RESUME BUILDER",
        font=("Arial", 24, "bold"),
        bg=BG,
        fg=CYAN
    ).pack(pady=20)

    fields = [
        "Full Name",
        "Email",
        "Mobile Number",
        "Career Objective",
        "Education Details",
        "Technical Skills",
        "Projects"
    ]

    form_frame = tk.Frame(win, bg=BG)
    form_frame.pack(pady=10)

    for label in fields:

        tk.Label(
            form_frame,
            text=label,
            font=("Arial", 12, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", pady=(8, 2))

        entry = tk.Entry(
            form_frame,
            font=("Arial", 12),
            width=55
        )
        entry.pack(pady=3)

        entries[label] = entry

    def generate_resume():

        data = {}

        for label, entry in entries.items():

            value = entry.get().strip()

            if not value:
                messagebox.showwarning(
                    "Missing Details",
                    f"Please enter {label}."
                )
                return

            data[label] = value

        resume = f"""
 ================================
          MY RESUME
 ================================

 Name: {data['Full Name']}
 Email: {data['Email']}
 Mobile: {data['Mobile Number']}

 CAREER OBJECTIVE
 {data['Career Objective']}

 EDUCATION
 {data['Education Details']}

 TECHNICAL SKILLS
 {data['Technical Skills']}

 PROJECTS
 {data['Projects']}

 ================================
 """

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
            initialfile="My_Resume.txt"
        )

        if not file_path:
            return

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(resume)

            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import (
                SimpleDocTemplate, Paragraph, Spacer
            )
            from reportlab.lib.styles import getSampleStyleSheet
            from reportlab.lib.styles import ParagraphStyle
            from reportlab.lib.enums import TA_CENTER
            from reportlab.lib import colors
            from xml.sax.saxutils import escape

            pdf_path = file_path.rsplit(".", 1)[0] + ".pdf"

            doc = SimpleDocTemplate(
                pdf_path,
                pagesize=A4
            )

            styles = getSampleStyleSheet()

            title_style = ParagraphStyle(
                "MyTitle",
                parent=styles["Title"],
                alignment=TA_CENTER,
                textColor=colors.darkblue
            )

            story = [
                Paragraph("MY RESUME", title_style),
                Spacer(1, 20)
            ]

            for line in resume.splitlines():

                if line.strip():
                    story.append(
                        Paragraph(
                            escape(line),
                            styles["Normal"]
                        )
                    )
                    story.append(Spacer(1, 6))

            doc.build(story)

            messagebox.showinfo(
                "Success",
                "Resume saved successfully in TXT and PDF format!"
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Unable to generate Resume:\n{error}"
            )

    tk.Button(
        win,
        text="Generate & Save Resume",
        command=generate_resume,
        bg=CYAN,
        fg=BG,
        font=("Arial", 13, "bold"),
        width=25
    ).pack(pady=20)

    # Professional Dashboard
def open_dashboard(user_email):
    root.withdraw()

    dashboard = tk.Toplevel(root)
    dashboard.title("CareerMind AI Dashboard")
    dashboard.state("zoomed")
    dashboard.configure(bg="#0B1220")
    dashboard.resizable(True, True)

    BG = "#0B1220"
    CARD = "#172338"
    CYAN = "#00D4FF"
    WHITE = "#FFFFFF"
    GREY = "#AAB7C4"

    # Close Dashboard
    def close_dashboard():
        dashboard.destroy()
        root.deiconify()

    dashboard.protocol("WM_DELETE_WINDOW", close_dashboard)

    # Sidebar
    sidebar = tk.Frame(dashboard, bg="#101B2D", width=240)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(
        sidebar,
        text="CareerMind AI",
        font=("Arial", 21, "bold"),
        bg="#101B2D",
        fg=CYAN
    ).pack(pady=(30, 5))

    tk.Label(
        sidebar,
        text="BUILD YOUR FUTURE",
        font=("Arial", 9),
        bg="#101B2D",
        fg=GREY
    ).pack(pady=(0, 35))

    # Main content
    content = tk.Frame(dashboard, bg=BG)
    content.pack(side="right", fill="both", expand=True)

    tk.Label(
        content,
        text="Dashboard",
        font=("Arial", 27, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(anchor="w", padx=35, pady=(30, 5))

    tk.Label(
        content,
        text=f"Welcome back, {user_email}!",
        font=("Arial", 12),
        bg=BG,
        fg=GREY
    ).pack(anchor="w", padx=35, pady=(0, 25))

    # Welcome Card
    welcome = tk.Frame(content, bg=CARD, height=145)
    welcome.pack(fill="x", padx=35, pady=5)
    welcome.pack_propagate(False)

    tk.Label(
        welcome,
        text="Your Career Journey Starts Here!",
        font=("Arial", 21, "bold"),
        bg=CARD,
        fg=CYAN
    ).pack(anchor="w", padx=25, pady=(25, 8))

    tk.Label(
        welcome,
        text="Explore your skills, build your resume and achieve your goals.",
        font=("Arial", 11),
        bg=CARD,
        fg=WHITE
    ).pack(anchor="w", padx=25)

    # Feature Heading
    tk.Label(
        content,
        text="Explore Features",
        font=("Arial", 19, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(anchor="w", padx=35, pady=(25, 15))

    # Feature Cards
    card_frame = tk.Frame(content, bg=BG)
    card_frame.pack(fill="x", padx=35)

    def make_card(parent, title, description, command, row, column):
        card = tk.Frame(
            parent,
            bg=CARD,
            width=340,
            height=145,
            highlightbackground=CYAN,
            highlightthickness=1
        )
        card.grid(row=row, column=column, padx=10, pady=10)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 16, "bold"),
            bg=CARD,
            fg=CYAN
        ).pack(anchor="w", padx=18, pady=(18, 8))

        tk.Label(
            card,
            text=description,
            font=("Arial", 10),
            bg=CARD,
            fg=WHITE
        ).pack(anchor="w", padx=18)

        tk.Button(
            card,
            text="Open →",
            command=command,
            bg=CYAN,
            fg=BG,
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(anchor="w", padx=18, pady=12)

    # Connect your existing feature functions here
    make_card(
        card_frame,
        "Career Recommendation",
        "Find the right career for your skills.",
        career_recommendation,
        0, 0
    )

    make_card(
        card_frame,
        "Resume Builder",
        "Create your professional resume.",
     resume_builder,
        0, 1
    )

    make_card(
        card_frame,
        "Skill Assessment",
        "Evaluate your technical skills.",
        skill_assessment,
        1, 0
    )

    make_card(
        card_frame,
        "Learning Resources",
        "Explore resources to improve your skills.",
        lambda: messagebox.showinfo(
            "Coming Soon",
            "Learning Resources coming soon!"
        ),
        1, 1
    )

    # Footer
    tk.Label(
        content,
        text="CareerMind AI | Build Your Future With AI",
        font=("Arial", 10),
        bg=BG,
        fg=GREY
    ).pack(side="bottom", pady=18)

    # Logout
    tk.Button(
        sidebar,
        text="Logout",
        command=close_dashboard,
        bg="#E74C3C",
        fg=WHITE,
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2"
    ).pack(side="bottom", fill="x", padx=20, pady=30)

# ==============================
# LOGIN SCREEN
# ==============================

login_frame = tk.Frame(root, bg=BG)
login_frame.pack(expand=True)

tk.Label(
    login_frame,
    text="CareerMind AI",
    font=("Arial", 30, "bold"),
    bg=BG,
    fg=CYAN
).pack(pady=(10, 5))

tk.Label(
    login_frame,
    text="Build Your Future With AI",
    font=("Arial", 12),
    bg=BG,
    fg=GREY
).pack(pady=(0, 25))

tk.Label(
    login_frame,
    text="LOGIN TO YOUR ACCOUNT",
    font=("Arial", 18, "bold"),
    bg=BG,
    fg=WHITE
).pack(pady=15)

tk.Label(
    login_frame,
    text="Email Address",
    font=("Arial", 11),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

email_entry = tk.Entry(
    login_frame,
    font=("Arial", 13),
    width=32
)
email_entry.pack(pady=8)

tk.Label(
    login_frame,
    text="Password",
    font=("Arial", 11),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

password_entry = tk.Entry(
    login_frame,
    font=("Arial", 13),
    width=32,
    show="*"
)
password_entry.pack(pady=8)


def login():
    email = email_entry.get().strip()
    password = password_entry.get()

    if not email or not password:
        messagebox.showwarning(
            "Missing Details",
            "Please enter email and password."
        )
        return

    try:
        if login_user(email, password):
            messagebox.showinfo(
                "Login Successful",
                "Welcome to CareerMind AI!"
            )
            open_dashboard(email)
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid email or password."
            )
    except Exception as error:
        messagebox.showerror(
            "Login Error",
            str(error)
        )


tk.Button(
    login_frame,
    text="LOGIN",
    command=login,
    bg=CYAN,
    fg=BG,
    font=("Arial", 13, "bold"),
    width=25,
    cursor="hand2"
).pack(pady=20)

tk.Button(
    login_frame,
    text="Create New Account / Register",
    command=open_registration,
    bg=CARD,
    fg=WHITE,
    font=("Arial", 11),
    width=30,
    cursor="hand2"
).pack(pady=5)

password_entry.bind(
    "<Return>",
    lambda event: login()
)

# Start Application
root.mainloop()

