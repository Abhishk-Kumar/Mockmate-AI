from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import os
from dotenv import load_dotenv
import streamlit as st
from pydantic import BaseModel, Field

load_dotenv()

# Initializing Session States


if "phase" not in st.session_state:
    st.session_state.phase=0
if "context_history" not in st.session_state:
    st.session_state.context_history=[
         SystemMessage(content="""
                                You are conducting an interview.
                                Ask ONLY ONE question.
                                Do NOT give feedback.
                                Do NOT ask multiple questions.
                                Wait for the candidate’s answer. """),
    ]
if "questions" not in st.session_state:
    st.session_state.questions=[]
if "answers" not in st.session_state:
    st.session_state.answers=[]
if "feedback" not in st.session_state:
    st.session_state.feedback=""
if "jd" not in st.session_state:
    st.session_state.jd=""
if "skills" not in st.session_state:
    st.session_state.skills=""

# Initializing Model

model=ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"), temperature=0.7, max_tokens=500)

#App fields

st.title("AI Interviewer Bot : Xon ")

# Building Schema for  structured design in pydantic 
# class InterviewResponse(BaseModel):
#     feedback: str = Field(description="Overall feedback for candidate's performance")
#     pros:list[str]= Field(description="List of strengths observed during the interview")
#     cons:list[str]= Field(description="List of weaknesses observed during the interview")


# phase 0 setup code 

if st.session_state.phase == 0:
    st.subheader("Tell us about job you are looking and skills you have : ")
    jd=st.text_area("Kindly Enter your job description: ")
    skills=st.text_input("Kindly Enter your Skills: ")
    if st.button ("Start Interview"):
        st.session_state.jd=jd
        st.session_state.skills=skills
        st.session_state.context_history.append(HumanMessage(content=f"Job description: {jd} \n Candidate skills : {skills}"))
        response=model.invoke(st.session_state.context_history)
        st.session_state.context_history.append(AIMessage(content=response.content))
        st.session_state.questions.append(response.content)

        st.session_state.phase=1
        st.rerun()

        #phase 1 to 5 ques ans loop
elif 1 <= st.session_state.phase <= 5:
    current_q_index = st.session_state.phase - 1

    st.progress(current_q_index / 5)
    st.caption(f"Question {st.session_state.phase} of 5")

    # Show all previous Q&A so user has context
    for i in range(current_q_index):
        st.markdown(f"**Q{i+1}:** {st.session_state.questions[i]}")
        st.markdown(f"**Your answer:** {st.session_state.answers[i]}")
        st.divider()

    # Show current question
    st.markdown(f"**Q{st.session_state.phase}:** {st.session_state.questions[current_q_index]}")

    answer = st.text_area("Your Answer", key=f"ans_{st.session_state.phase}") 
    if st.button("Submit Answer"):
        st.session_state.answers.append(answer)
        st.session_state.context_history.append(HumanMessage(content=answer))
        if st.session_state.phase < 5:
            response=model.invoke(st.session_state.context_history)
            st.session_state.context_history.append(AIMessage(content=response.content))
            st.session_state.questions.append(response.content)
            
        st.session_state.phase +=1
        st.rerun()

#phase 6 feedback screen
elif st.session_state.phase == 6:
    st.subheader("Interview completed Sucessfully")
    st.progress(1.0)

    st.markdown("Your Interview Recap: ")
    for i in range(5):
        st.markdown(f"**Q{i+1}:** {st.session_state.questions[i]}")
        st.markdown(f"**Your answer:** {st.session_state.answers[i]}")
        # st.markdown(f"feedback for")
        st.divider()

    if not st.session_state.feedback:
        st.session_state.context_history.append(HumanMessage(content="Give complete feedbacl for all questions"))
        response=model.invoke(st.session_state.context_history)
        st.session_state.feedback=response.content
        
    st.markdown("Feedback is:")
    st.write(st.session_state.feedback)

    if st.button("Start Over"):
        for key in list (st.session_state.keys()):
            del st.session_state[key]
        st.rerun()



# if st.button("Start Interview"):
#             context_history.append(HumanMessage(content=f"Job Description: {job_description} \n Candidate Skills: {candidate_skills}"))
#             response=model.invoke(context_history)
#             st.subheader(f"Question : {response.content}")
#             context_history.append(AIMessage(content=response.content))
#             ans=st.text_area("Write your answer here :")
#             context_history.append(HumanMessage(content=ans))
   


            
           

        
