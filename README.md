# 🤖 AI Resume Analyzer

An AI-powered resume analysis application built with **Python, Streamlit, and Google Gemini AI**. It helps job seekers evaluate their resumes, identify missing skills, check estimated ATS compatibility, and receive personalized suggestions to improve their resumes for specific job descriptions.

## 🌟 Features

- **Resume Upload:** Upload resumes in PDF, DOCX, JPG, JPEG, PNG, and WEBP formats.
- **AI-Powered Analysis:** Analyze resumes using Google Gemini AI.
- **ATS Compatibility Score:** Calculate an estimated ATS score based on job description matching.
- **Skill Matching:** Identify matching and missing skills.
- **Resume Section Detection:** Check important sections such as education, experience, skills, and projects.
- **AI Feedback:** Get personalized resume strengths, weaknesses, and improvement suggestions.
- **Professional Summary Rewrite:** Generate an improved professional summary.
- **Interview Preparation:** Generate potential interview questions based on the resume and target job.
- **Skill Recommendations:** Discover skills that could improve your job compatibility.
- **PDF Report:** Download your resume analysis report as a PDF.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini AI | AI-powered resume analysis |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Plotly | Data visualization |
| Pandas | Data handling |
| ReportLab | PDF report generation |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── modules/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── ats_analyzer.py
│   ├── ai_analyzer.py
│   └── report_generator.py
│
└── assets/
    └── style.css
```

## ⚙️ Installation and Setup

Follow these steps to run the project on your local computer.

### 1. Clone the repository

```bash
git clone https://github.com/Mohd-shawez/AI-Resume-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

For Windows:

```powershell
py -3.12 -m venv venv
```

### 4. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 🔑 Gemini API Configuration

This project uses the Google Gemini API for AI-powered resume analysis and image-based resume text extraction.

### Step 1: Get a Gemini API key

Visit [Google AI Studio](https://aistudio.google.com/) and create an API key.

### Step 2: Create a `.env` file

Create a `.env` file in the root directory of your project.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=your_available_gemini_model
```

Replace the placeholder values with your actual API key and an available Gemini model ID.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

## ▶️ Run the Application

After completing the installation and API configuration, run:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## ☁️ Deployment

This application can be deployed using **Streamlit Community Cloud**.

### Deployment steps

1. Upload your project to GitHub.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Click **Create app**.
5. Select your AI Resume Analyzer repository.
6. Select the `main` branch.
7. Set the main file path to `app.py`.
8. Add your Gemini API key in the Streamlit Secrets settings.
9. Click **Deploy**.

Add the following to Streamlit Secrets:

```toml
GEMINI_API_KEY = "your_actual_gemini_api_key"
```

Make sure your `config.py` is configured to read the API key from `st.secrets` when deploying.

## 🔄 Application Workflow

```text
        User Uploads Resume
                |
                v
       Resume Text Extraction
                |
                v
      Enter Job Description
                |
                v
         ATS Analysis
                |
                v
       Google Gemini AI
                |
                v
       Resume Evaluation
                |
        +-------+-------+
        |       |       |
        v       v       v
      ATS    AI Feedback  Skill
      Score  & Suggestions Matching
                |
                v
        Generate PDF Report
```

## 🔮 Future Enhancements

The following features are planned for future versions:

- AI Resume Builder
- AI Resume Rewriter
- Resume template selection
- Analysis history and report management
- Interactive interview preparation
- Personalized career roadmap
- Multiple job description comparison
- Improved ATS keyword analysis

## 🔐 Privacy and Security

- API keys are stored in environment variables or Streamlit Secrets.
- Resume content is processed using the configured AI service.
- Users should provide consent before submitting resume information for AI analysis.
- Avoid uploading sensitive personal information unnecessarily.
- Do not commit `.env` files or API credentials to GitHub.

## ⚠️ Disclaimer

The ATS compatibility score provided by this application is an estimated score based on its own keyword and section-matching logic. Different employers and applicant tracking systems may use different evaluation methods.

AI-generated feedback is intended to assist users in improving their resumes and does not guarantee interview shortlisting or employment.

## 👨‍💻 Developer

**Mohd Shawez**

MCA Student | Python Developer | AI & Web Development Enthusiast

GitHub: [Mohd-shawez](https://github.com/Mohd-shawez)

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

**Built with Python, Streamlit, and Google Gemini AI.**
