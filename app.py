import streamlit as st
from groq import Groq

st.set_page_config(page_title="AFXX AI Interview Assistant")

st.title("BARANI AI INTERVIEW ASSISTANT")
st.caption("Created by barani")

role = st.selectbox(
    "Job Role",
    ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer"]
)

key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key=key)

prompt = "Generate 5 interview questions for the role of " + role

if st.button("Generate Response"):

    with st.spinner("Generating interview questions..."):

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
