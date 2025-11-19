import streamlit as st
import time
import requests

st.set_page_config(page_title="CareerMate_AI", page_icon='')
st.title(' CareerMate_AI')
st.subheader('Your Personal Career Guide & Interview Prep Buddy ')

API_KEY = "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"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

tab1, tab2 = st.tabs([" Career Guidance Agent", " Interview Preparation Bot"])

with tab1:
    st.markdown('##  Ask anything career related ##')
    user_input = st.text_input("What do you want help with?", placeholder="eg: I want to become a Data Scientist")
    if st.button("Career Guidance") and user_input:
        system_prompt = "You are a helpful AI career advisor. Give clear steps, resources, and tips for the user's query."
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
        payload = {
            "model": "mistralai/mixtral-8x7b-instruct",
            "messages": messages
        }

        with st.spinner("Thinking..."):
            res = requests.post(API_URL, headers=headers, json=payload)
            if res.status_code == 200:
                reply = res.json()["choices"][0]["message"]["content"]
                st.success("Here’s some guidance for you:")
                st.write(reply)
            else:
                st.error("Error: Could not connect to OpenRouter API.")

with tab2:
    st.markdown("##  Practice your interview skills ##")
    
   
    st.subheader(" Setup Your Interview")
    interest = st.selectbox("Select Your Area of Interest", ["Data Science", "Web Development", "AI/ML", "Cybersecurity", "UI/UX", "Other"])
    module = st.selectbox("Choose the Module", ["HR", "Technical", "Manager"])
    difficulty = st.selectbox("Select Difficulty Level", ["Easy", "Medium", "Hard"])
    
    st.info(" Note: Each question has a 30-second time limit. Answer quickly to simulate a real interview environment.")

    if st.button(" Start Your Interview"):
        st.session_state.start = True
        st.session_state.current_qn = 0
        st.session_state.answers = []
        st.session_state.timer_start = time.time()

    questions = {
        "HR": {
            "Easy": ["Tell me about yourself.", "Why do you want this job?"],
            "Medium": ["Describe a conflict you faced and how you resolved it."],
            "Hard": ["What is your biggest weakness and how are you working to improve it?"]
        },
        "Technical": {
            "Easy": ["What is a variable in Python?", "Explain a for loop."],
            "Medium": ["What is the difference between list and tuple?"],
            "Hard": ["How does backpropagation work in a neural network?"]
        },
        "Manager": {
            "Easy": ["What makes a good team leader?"],
            "Medium": ["Describe your approach to project management."],
            "Hard": ["How do you handle team underperformance during deadlines?"]
        }
    }

    if st.session_state.get("start", False):
        qn_list = questions[module][difficulty]
        current_qn_index = st.session_state.current_qn
        if current_qn_index < len(qn_list):
            st.subheader(f" Question {current_qn_index + 1}")
            st.write(qn_list[current_qn_index])

            answer = st.text_area(" Your Answer", key=f"answer_{current_qn_index}")

            elapsed = int(time.time() - st.session_state.timer_start)
            remaining_time = max(0, 30 - elapsed)
            st.write(f" Time Remaining: {remaining_time} seconds")

            if remaining_time <= 0 or st.button(" Next"):
                st.session_state.answers.append(answer)
                st.session_state.current_qn += 1
                st.session_state.timer_start = time.time()
                st.rerun()  
        else:
            st.success(" Interview Completed!")
            st.write("Your responses:")
            for i, ans in enumerate(st.session_state.answers):
                st.write(f"**Q{i+1}:** {qn_list[i]}")
                st.write(f"**Your Answer:** {ans}")

    st.subheader(" Virtual Interview")
    virtual_interview = st.button("Start Virtual Interview")
    
    if virtual_interview:
        st.write(" Waiting for blast!!")
        time.sleep(2)  
        st.write(" Virtual Interview Starting...")
    
