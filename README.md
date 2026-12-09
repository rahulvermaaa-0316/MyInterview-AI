# MyInterview AI – AI-Powered Mock Interview Platform

**Your Personal AI Interview Partner**

MyInterview AI is an AI-powered mock interview platform designed to help candidates practice job interviews, improve their interview skills, and receive AI-generated feedback on their performance.

The platform provides a structured interview experience through candidate information collection, resume analysis, AI-generated interview questions, interview sessions, and performance evaluation.

## Features

- **User Authentication:** Secure login and signup functionality.
- **Interactive Landing Page:** Clean interface to introduce the platform and start an interview.
- **Candidate Information Collection:** Collects candidate details through an interactive chat-based flow.
- **Resume Upload & Parsing:** Upload PDF resumes and extract relevant candidate information.
- **AI Interview Questions:** Generate interview questions based on candidate information and resume details.
- **Text Interview:** Practice interviews through a text-based interaction.
- **Video Interview:** Experience a video interview mode with AI avatar integration.
- **AI-Powered Evaluation:** Get feedback and scores based on interview responses.
- **Performance Report:** View overall score, resume fit, question-wise feedback, missing skills, and project suggestions.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Web application and UI |
| Groq API | AI-powered question generation and evaluation |
| Beyond Presence API | AI avatar integration |
| SQLite | User authentication data storage |
| PyPDF | PDF resume text extraction |
| HTML / CSS | UI styling |

## How It Works

1. **Sign Up / Login:** Create an account or log in.
2. **Enter Candidate Details:** Provide relevant personal and professional information.
3. **Upload Resume:** Upload your resume in PDF format.
4. **AI Analysis:** The application extracts resume information and prepares interview questions.
5. **Start Interview:** Choose the available interview experience.
6. **AI Evaluation:** Responses are evaluated using AI.
7. **View Report:** Review scores, feedback, missing skills, and improvement suggestions.

## Project Structure

```text
MyInterview-AI/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── auth.py
├── landing.py
├── ai_helpers.py
├── avatar.py
├── utils.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── PRD.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rahulvermaaa-0316/MyInterview-AI.git
```

### 2. Navigate to the Project

```bash
cd MyInterview-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

Add your required API credentials to the local `.env` file.

**Important:** Never upload your actual API keys or `.env` file to GitHub.

For Streamlit Community Cloud, open your app's **Settings → Secrets** and add the
keys in TOML format:

```toml
GROQ_API_KEY = "your-groq-api-key"
BEY_API_KEY = "your-beyond-presence-api-key"
```

Save the secrets, then reboot the app if it does not restart automatically. Do not
commit real API keys to this repository.

### 6. Run the Application

```bash
streamlit run landing.py
```

Open the local URL displayed in your terminal.

## Project Objectives

- Make interview preparation more accessible.
- Provide an interactive mock interview experience.
- Help candidates identify their strengths and weaknesses.
- Give actionable AI-generated feedback.
- Help students prepare for real-world job interviews.

## Future Scope

- Interview history and performance tracking.
- More interview categories and job-specific question sets.
- Advanced analytics and progress tracking.
- Improved personalization based on previous interview performance.

## Developer

**Rahul Verma**

B.Tech – Information Technology

GitHub: [rahulvermaaa-0316](https://github.com/rahulvermaaa-0316)

LinkedIn: [rahulverma0316](https://www.linkedin.com/in/rahulverma0316/)

## Acknowledgements

This project is an adaptation and customization of the original [AI Interviewer](https://github.com/bhargav3929/ai-interviewer) project. Original project credits and applicable license terms are acknowledged.

---

**MyInterview AI – Your Personal AI Interview Partner**

*Practice Smarter. Interview Better. Grow Confidently.*
