import os
from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).with_name(".env"))

API_KEY = os.getenv("WATSONX_API_KEY")
PROJECT_ID = os.getenv("WATSONX_PROJECT_ID")
URL = os.getenv("WATSONX_URL")

MODEL_ID = "ibm/granite-4-h-small"

if not all([API_KEY, PROJECT_ID, URL]):
    raise ValueError("Missing IBM credentials. Check your .env file.")

model = ModelInference(
    model_id=MODEL_ID,
    credentials=Credentials(url=URL, api_key=API_KEY),
    project_id=PROJECT_ID,
    params={"max_new_tokens": 700, "temperature": 0.3}
)

def ask_granite(prompt):
    messages = [{"role": "user", "content": prompt}]
    response = model.chat(messages=messages)
    return response["choices"][0]["message"]["content"]

def simplify_content(text, level):
    prompt = f"""
Simplify this academic content for a student.
Learning level: {level}
Use simple language, headings, bullet points,
explain difficult terms and include examples.
Preserve technical accuracy.
Content:
{text}
"""
    return ask_granite(prompt)

def generate_summary(text):
    prompt = f"""
Create a structured summary of this academic content.
Include main topic, important concepts,
key takeaways and definitions.
Content:
{text}
"""
    return ask_granite(prompt)

def answer_question(text, question):
    prompt = f"""
Answer the student's question using only the
provided academic material.
If the answer is unavailable, say so.
Material:
{text}
Question:
{question}
"""
    return ask_granite(prompt)