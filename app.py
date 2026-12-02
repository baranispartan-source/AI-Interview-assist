
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(page_title="AI Interview Assistant")

# App title
st.title("BARANI AI INTERVIEW ASSISTANT")
st.caption("Created by Barani")

# Job role selection
role = st.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)

# Get API key from Streamlit secrets
try:
    key = st.secrets["GROQ_API_KEY"]
    client = Groq(api_key=key)
except Exception:
    st.error("GROQ_API_KEY is missing. Please configure your API key.")
    st.stop()

# Generate prompt
prompt = f"Generate 5 interview questions for the role of {role}. Include clear and relevant technical questions."

# Generate questions
if st.button("Generate Response"):

    with st.spinner("Generating interview questions..."):

        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a technical interviewer with 10 years of experience."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

            st.subheader("Interview Questions")
            st.write(output)

        except Exception as e:
            st.error(f"Error generating questions: {e}")
