# EduSimplify AI

### Course Content Simplification Agent

EduSimplify AI is an AI-powered educational assistant designed to help students understand complex academic content through simple and personalized explanations.

## Features

- PDF and TXT document upload
- Academic content simplification
- Beginner, Intermediate and Advanced learning levels
- Automatic summary generation
- Question answering from uploaded study material
- Downloadable simplified notes

## Technologies Used

- Python
- Streamlit
- IBM watsonx.ai
- IBM Granite 4 H Small
- IBM watsonx.ai Python SDK
- PyPDF

## Project Structure

EduSimplify-AI/
- app.py
- granite_model.py
- document_processor.py
- requirements.txt
- README.md
- .gitignore

## Installation

1. Clone the repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Configure IBM credentials in a local .env file.
4. Run the application:

   streamlit run app.py

## AI Model

IBM Granite 4 H Small through IBM watsonx.ai.

## Purpose

To make academic learning easier, more accessible and personalized.