# AI Text Summarizer

## TXON AI Engineer Internship - Task 01

An AI-powered Python application that summarizes
articles into three concise bullet points using
the Groq API and GPT-OSS-20B language model.

## Features

- AI-powered text summarization
- Console input
- Text file input
- Menu-driven interface
- Input validation
- Error handling
- Save and view summaries
- Automated unit testing

## Technologies Used

- Python
- Groq API
- GPT-OSS-20B
- Python-dotenv
- Unittest
- VS Code

## Installation

1. Create a virtual environment:

       python -m venv .venv

2. Activate the virtual environment:

       .\.venv\Scripts\Activate.ps1

3. Install dependencies:

       python -m pip install -r requirements.txt

4. Create a .env file and add your API key:

       GROQ_API_KEY=your_api_key_here

## Run the Application

    python ai_summarizer.py

## Run Automated Tests

    python -m unittest test_summarizer -v

## Test Results

- Total unit tests: 5
- Passed: 5
- Failed: 0

## Learning Outcomes

- Python programming
- AI API integration
- Prompt engineering
- File handling
- Exception handling
- Debugging
- Unit testing

## Limitations

- Requires internet access.
- Subject to API usage limits.
- AI-generated summaries may contain inaccuracies.
- Groq is used as an alternative API provider,
  subject to TXON approval.

## Author

Vaishnavi Aleti

## Acknowledgement

Developed as part of the TXON AI Engineer
Internship Program.
