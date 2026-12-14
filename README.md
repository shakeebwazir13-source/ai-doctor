# ai-d
# 🩺 CareAI - Online Doctor Consultation AI Application

## Project Introduction

CareAI is an AI-powered Online Doctor Consultation Application
developed using Python, Streamlit and Google's Gemini API.

The application helps patients understand general health information,
describe their symptoms and prepare for consultations with qualified
healthcare professionals.

CareAI provides general health education. It does not replace
professional doctors, provide confirmed diagnoses or prescribe medicines.

## Main Features

1. Patient Information
   - Patient Name
   - Age
   - Gender
   - Basic Health Information

2. AI Doctor Consultation
   - Describe symptoms
   - AI-powered health information
   - Possible causes explained in simple language
   - Medical specialist suggestions
   - Medical attention guidance

3. Medical Categories
   - General Physician
   - Cardiologist
   - Dermatologist
   - Neurologist
   - Dentist
   - Pediatrician
   - Orthopedic Specialist

4. Chat Interface
   - Interactive AI chat
   - Conversation history
   - Follow-up questions
   - Clear chat functionality

5. Medical Safety
   - Medical disclaimer
   - Emergency keyword warnings
   - No confirmed diagnoses
   - No medication prescriptions
   - Patient privacy guidance

## Technologies Used

- Python
- Streamlit
- Google AI Studio
- Google Gemini Flash
- Google Gen AI Python SDK
- GitHub
- Streamlit Community Cloud

## Project Structure

online-doctor-consultation-ai/

    app.py
    requirements.txt
    README.md

## Installation Instructions

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Python 3.10 or newer is recommended.

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

Open the VS Code terminal.

### Step 3: Create a Virtual Environment

Windows:

    python -m venv venv

Activate it:

    venv\Scripts\activate

### Step 4: Install Dependencies

Run:

    pip install -r requirements.txt

This installs Streamlit and the Google Gen AI SDK.

## Google Gemini API Key Setup

### Step 1

Open Google AI Studio:

https://aistudio.google.com/

### Step 2

Sign in using your Google account.

### Step 3

Open the API key page:

https://aistudio.google.com/app/apikey

### Step 4

Create an API key.

Copy your API key and keep it private.

Never upload your API key to GitHub.

## Configure Gemini API Key

There are two ways to configure your API key.

### Method 1: Windows PowerShell

Run this command:

    $env:GEMINI_API_KEY="YOUR_API_KEY"

Replace YOUR_API_KEY with your actual Gemini API key.

This works for the current terminal session.

### Method 2: Streamlit Secrets

Create a folder named:

    .streamlit

Inside it, create:

    secrets.toml

Add:

    GEMINI_API_KEY = "YOUR_API_KEY"

Save the file.

Never upload secrets.toml to GitHub.

## Run the Application

Open your terminal inside the project folder.

Run:

    streamlit run app.py

Your application will open in your browser.

Local application address:

    http://localhost:8501

## How to Use CareAI

1. Open the application.
2. Enter patient information in the sidebar.
3. Select a medical category.
4. Open AI Consultation.
5. Describe your symptoms.
6. Submit your question.
7. Read the AI-generated health information.
8. Ask follow-up questions if necessary.

## Upload Project to GitHub

### Step 1

Create a GitHub account:

https://github.com/

### Step 2

Create a new repository.

Repository name:

    online-doctor-consultation-ai

### Step 3

Open the terminal inside your project folder.

Initialize Git:

    git init

### Step 4

Add your project files:

    git add app.py requirements.txt README.md

### Step 5

Commit your project:

    git commit -m "Initial CareAI project"

### Step 6

Connect your GitHub repository.

Replace the example URL with your own repository URL:

    git branch -M main

    git remote add origin https://github.com/YOUR-USERNAME/online-doctor-consultation-ai.git

### Step 7

Upload your project:

    git push -u origin main

Your project is now uploaded to GitHub.

IMPORTANT:
Make sure your API key and secrets.toml are not uploaded.

## Deploy Using Streamlit Community Cloud

### Step 1

Open:

https://share.streamlit.io/

### Step 2

Sign in using your GitHub account.

### Step 3

Click Create App.

### Step 4

Select your GitHub repository.

Repository:

    online-doctor-consultation-ai

Branch:

    main

Main file:

    app.py

### Step 5

Open Advanced Settings.

Select Python 3.12.

### Step 6

Find the Secrets section.

Add your Gemini API key:

    GEMINI_API_KEY = "YOUR_API_KEY"

### Step 7

Click Deploy.

Wait for the application to finish deploying.

Streamlit will provide a public application URL.

## Testing Instructions

Test the following features:

1. Open the application successfully.
2. Enter patient information.
3. Change the medical category.
4. Submit a general health question.
5. Check the Gemini response.
6. Ask a follow-up question.
7. Confirm conversation history works.
8. Test the emergency warning using a phrase such as:
   "I have severe chest pain."
9. Clear the chat history.
10. Remove the API key temporarily and check the error handling.

## Medical Disclaimer

CareAI is an educational health-information application.

It does not provide medical diagnoses, prescribe medicines
or replace qualified healthcare professionals.

For medical emergencies, contact local emergency services
or visit the nearest emergency department.

## Privacy and Security

- Do not enter unnecessary personal information.
- Patient names are not sent to Gemini.
- Health questions and limited patient context are sent
  to Google's Gemini API.
- Chat history is maintained in the active Streamlit session.
- No permanent patient database is included.
- Never publish API keys on GitHub.

This beginner project is not designed for storing real
medical records or making clinical decisions.

## Official Documentation

Google AI Studio:
https://aistudio.google.com/

Gemini API:
https://ai.google.dev/gemini-api/docs

Google Gen AI SDK:
https://googleapis.github.io/python-genai/

Streamlit:
https://docs.streamlit.io/

GitHub:
https://github.com/

Streamlit Community Cloud:
https://share.streamlit.io/

## Developer

Project: CareAI - Online Doctor Consultation AI Application

Programming Language: Python

Framework: Streamlit

AI Model: Google Gemini Flash
octor
