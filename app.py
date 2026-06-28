
import streamlit as st
from calculator import Calculator 

calculator = Calculator()

st.title("AI CALCULATOR")

question = st.text_input("Ask ant thing to this calculator")               

if st.button("ASK"):
    
    if question.strip():
        answer =  calculator.solve(question)
        
        st.subheader("ANSWER")
        st.write(answer)
    else:
        st.warning("Please enter a question...")