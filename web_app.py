import streamlit as st
import database

st.set_page_config(
    page_title="CareerMind AI",
    page_icon="🚀",
    layout="centered"
)

database.create_table()

st.markdown("""
<style>
.stApp {
    background-color: #0B1220;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton > button {
    background-color: #00D4FF;
    color: #0B1220;
    font-weight: bold;
    border-radius: 10px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "user_email" not in st.session_state:
    st.session_state.user_email = ""

st.title("🚀 CareerMind AI")
st.subheader("Build Your Future With AI")

st.markdown("---")

if st.session_state.logged_in:

    st.success(f"Welcome, {st.session_state.user_name}!")

    st.subheader("Your Career Dashboard")
    st.write("Choose a feature to continue your journey.")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🎯 Career Recommendation"):
            st.session_state.page = "career"
            st.rerun()

    with col2:
        if st.button("📄 Resume Builder"):
            st.session_state.page = "resume"
            st.rerun()
            

if "page" not in st.session_state:
    st.session_state.page = "dashboard"
    if "user_email" not in st.session_state:
                  st.session_state.user_email = ""


    
if st.session_state.page == "career":

    st.header("🎯 Career Recommendation")
    st.write("Find the right career based on your skills and interests.")

    interest = st.selectbox(
        "Select Your Interest",
        [
            "Software Development",
            "Web Development",
            "Data Analytics",
            "Artificial Intelligence",
            "Cybersecurity"
        ]
    )

    skills = st.multiselect(
        "Select Your Skills",
        [
            "Python",
            "Java",
            "C++",
            "HTML",
            "CSS",
            "JavaScript",
            "SQL",
            "Problem Solving"
        ]
    )

    if st.button("Get Career Recommendation"):

        career_options = {
            "Software Development": "Software Developer",
            "Web Development": "Web Developer",
            "Data Analytics": "Data Analyst",
            "Artificial Intelligence": "AI/ML Engineer",
            "Cybersecurity": "Cybersecurity Analyst"
        }

        st.success(
            f"Recommended Career: {career_options[interest]}"
        )

        st.write("Your Selected Skills:", ", ".join(skills) if skills else "No skills selected")

    if st.button("Back to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()

    elif st.session_state.page == "resume":

      st.header("📄 Resume Builder")
    st.write("Create your professional resume.")

    with st.form("resume_form"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Mobile Number")

        objective = st.text_area("Career Objective")
        education = st.text_area("Education Details")
        skills = st.text_area("Technical Skills")
        projects = st.text_area("Projects")

        submit = st.form_submit_button("Generate Resume")

    if submit:

        if not name or not email:
            st.warning("Please enter your name and email.")

        else:
            resume = f"""
CAREER RESUME

Name: {name}
Email: {email}
Mobile: {phone}

CAREER OBJECTIVE
{objective}

EDUCATION
{education}

TECHNICAL SKILLS
{skills}

PROJECTS
{projects}
"""

            st.success("Your Resume is Ready!")

            st.text_area(
                "Resume Preview",
                resume,
                height=350
            )

            st.download_button(
                label="Download Resume",
                data=resume,
                file_name="My_Resume.txt",
                mime="text/plain"
            )

    if st.button("Back to Dashboard"):
        st.session_state.page = "dashboard"
        st.rerun()

    

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.session_state.user_email = ""
        st.session_state.page = "dashboard"
        st.rerun()

else:

    choice = st.radio(
        "Choose an option",
        ["Login", "Create New Account"],
        horizontal=True
    )

    if choice == "Login":

        st.header("Welcome Back!")

        email = st.text_input("Email Address")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):
            if email and password:
                if database.login_user(email, password):

                    conn = database.connect_db()
                    cursor = conn.cursor()
                    cursor.execute(
                        "SELECT name FROM users WHERE email = ?",
                        (email,)
                    )
                    user = cursor.fetchone()
                    conn.close()

                    st.session_state.logged_in = True
                    st.session_state.user_name = user[0]
                    st.session_state.user_email = email

                    st.rerun()

                else:
                    st.error("Invalid email or password!")
            else:
                st.warning("Please enter email and password.")

    else:

        st.header("Create Your Account")

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        password = st.text_input(
            "Create Password",
            type="password"
        )
        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Register Now"):

            if not name or not email or not password:
                st.warning("Please fill all fields.")

            elif password != confirm_password:
                st.error("Passwords do not match!")

            elif len(password) < 6:
                st.error("Password must be at least 6 characters.")

            else:
                success = database.register_user(
                    name, email, password
                )

                if success:
                    st.success(
                        "Registration successful! Please Login."
                    )
                else:
                    st.error("Email already registered!")

st.markdown("---")
st.caption("CareerMind AI | Build Your Future")