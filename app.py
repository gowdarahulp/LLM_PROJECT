import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistsnt")
st.caption("Launched by Rahul p")
st.caption("THis application generates Questions and answers for interviews")
role = st.selectbox("Job role" ,["python Developer", "ML Developer","Data Analyst","software Engineer" , "Devops Engineer", "Network Engineer"] )
Difficulty = st.selectbox("difficulty",["begineer","intermediate","advanced"])
model = st.selectbox("Model",["gpt-oss-20b","gpt-oss-120b","gpt-oss-safeguard-20b"])
key = st.secrets['GROQ_API_KEY']
prompt = "give 5 frequently asked interview questions with answers for the job role" + role + " with " + difficulty + "difficulty level"
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
    model = mymodel,
    message = [
      {
        "role" : "system",
        "content" : "you are an expert and experienced Technical Interviewer"
      },
      {
        "role" : "user",
        "content" : prompt
      } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
  st.caption("Powered by GitHub and Streamlit")
                           
