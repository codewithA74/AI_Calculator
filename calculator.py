
from groq import Groq
from dotenv import load_dotenv
import os                      

load_dotenv()

class Calculator:
    def __init__(self):
        self.calculator_name="AI Calculator"
        self.ai_model="Groq AI"
        self.version="1.0"
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def solve(self,question):

        response=self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"user",
                    "content":question
                }
            ]
           
        )
      
       
        answer = response.choices[0].message.content

        return answer
      
  
