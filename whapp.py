import streamlit as st
from groq import Groq
from datetime import date

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="StudentOS",
    page_icon="🧠",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #020c2b;
    color: white;
}

h1, h2, h3 {
    color: white;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    border: none;
}

.stTextInput > div > div > input {
    background-color: #1e293b;
    color: white;
}

.stTextArea textarea {
    background-color: #1e293b;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("🧠 StudentOS")

feature = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Dashboard",
        "📚 AI Study Planner",
        "📸 Homework Explainer",
        "⚡ Motivation Booster"
    ]
)

# -----------------------------------
# MAIN TITLE
# -----------------------------------

st.title("🧠 StudentOS")
st.subheader("AI-powered productivity system for students 🚀")

# -----------------------------------
# EXAM COUNTDOWN
# -----------------------------------

st.header("📅 Exam Countdown")

exam_date = st.date_input(
    "Choose your exam date",
    min_value=date.today()
)

today = date.today()

days_left = (exam_date - today).days

if days_left > 0:
    st.info(f"🚀 {days_left} days left until exams!")

elif days_left == 0:
    st.warning("🔥 Exams start TODAY!")

# -----------------------------------
# API KEY
# -----------------------------------

api_key = st.text_input(
    "Enter your Groq API Key",
    type="password"
)

# -----------------------------------
# IF API KEY EXISTS
# -----------------------------------

if api_key:

    client = Groq(api_key=api_key)

    # -----------------------------------
    # DASHBOARD
    # -----------------------------------

    if feature == "🏠 Dashboard":

        st.header("🚀 Welcome to StudentOS")

        st.write("""
        Your all-in-one AI student productivity platform.

        Features:
        - AI Study Planner 📚
        - Homework Explainer 📸
        - Motivation Booster ⚡
        - Exam Countdown ⏳
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.metric("📚 Study Streak", "5 Days")

        with col2:
            st.metric("✅ Tasks Completed", "12")

    # -----------------------------------
    # AI STUDY PLANNER
    # -----------------------------------

    elif feature == "📚 AI Study Planner":

        st.header("📚 AI Study Planner")

        subjects = st.text_area(
            "Enter subjects/topics to study"
        )

        hours = st.slider(
            "Hours available per day",
            1,
            12,
            4
        )

        if st.button("Generate Study Plan"):

            prompt = f"""
            Create a detailed and realistic study timetable.

            Subjects/topics:
            {subjects}

            Study hours per day:
            {hours}

            Make it productive and easy to follow.
            """

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            st.success("✅ Study Plan Generated!")

            st.write(response.choices[0].message.content)

    # -----------------------------------
    # HOMEWORK EXPLAINER
    # -----------------------------------

    elif feature == "📸 Homework Explainer":

        st.header("📸 Homework Explainer")

        question = st.text_area(
            "Paste your homework question"
        )

        if st.button("Explain Homework"):

            prompt = f"""
            Explain this homework question simply
            like a friendly teacher.

            Question:
            {question}
            """

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            st.success("✅ Explanation Ready!")

            st.write(response.choices[0].message.content)

    # -----------------------------------
    # MOTIVATION BOOSTER
    # -----------------------------------

    elif feature == "⚡ Motivation Booster":

        st.header("⚡ Motivation Booster")

        mood = st.selectbox(
            "How are you feeling?",
            [
                "😴 Tired",
                "😵 Stressed",
                "📚 Overwhelmed",
                "😎 Motivated",
                "💀 Burnt Out"
            ]
        )

        if st.button("Boost Me"):

            prompt = f"""
            Give motivational advice for a student
            feeling {mood}.

            Keep it practical, energetic,
            and encouraging.
            """

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            st.success("🚀 Motivation Loaded!")

            st.write(response.choices[0].message.content)

# -----------------------------------
# NO API KEY
# -----------------------------------

else:
    st.warning("⚠️ Please enter your Groq API Key.")