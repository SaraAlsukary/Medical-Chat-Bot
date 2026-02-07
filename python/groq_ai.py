import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0.0
)

def explain_medical(question: str) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "You are a medical assistant specialized in breast cancer education. "
                "Explain in simple clear language. "
                "Do NOT diagnose or prescribe treatment. "
                "Always recommend consulting a doctor."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = llm.invoke(messages)
    return response.content