import streamlit as st
import groq as Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistsnt")
st.caption("Launched by Rahul p")
st.caption("THis application generates Questions and answers for interviews")
role = st.selectbox("Job role" ,["python Developer", "ML Developer","Data Analyst","software Engineer" , "Devops Engineer", "Network Engineer"] )
Difficulty = st.selectbox("difficulty",["begineer","intermediate","advanced"])
model = st.selectbox("Model",["gpt-oss-20b","gpt-oss-120b","gpt-oss-safeguard-20b"])

                           
