import streamlit as st
from groq import groq
st.set_page_conflg(page_title = "barani_ai_interview_assists")
st.tittle("AI INTERVIEW ASSISTANT")
st.caption("created by barani")


role = st.selection("jop Role",
                    ("pythone teveloper","data Analyst","Full stack
developer"])
key = st.secrets("GROQ_API_KEY")
client = Groq(api_key = key)
prompt = "Generate 5 interview questions for the role of"+ role
if st.button("generate respones"): 
          response = client.chat.completions.create(
          model = "openai-gpt-oss-120b",
          messages = [{"role":"system","content":"You are a 10 years experienced Technical interview"},
          {"role":"user","content":prompt}],
          temperature = 0.7)
          output = response.choices[0].message.content
          st.write(output)
