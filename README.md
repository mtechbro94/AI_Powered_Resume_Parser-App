# LLM Powered Resume Parser App

This app uses Streamlit and Google Gemini (via LangChain) to parse resumes and extract structured information using LLMs. It supports PDF, DOCX, and TXT files, as well as pasted text.

## Features

- Upload resumes in PDF, DOCX, or TXT format
- Paste resume text directly
- Extracts Name, Email, Phone, Skills, Experience, Education, Projects, Certifications, Languages
- Uses Google Gemini LLM via LangChain
- Displays parsed JSON output

## Setup Instructions

### 1. Clone the Repository

```
git clone <your-repo-url>
cd resume_parser_app
```

### 2. Create and Activate Python Virtual Environment

```
python -m venv myenv
myenv\Scripts\activate  # On Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

If you don't have a `requirements.txt`, install manually:

```
pip install streamlit langchain langchain-community langchain-google-genai python-dotenv docx2txt
```

### 4. Set Up Google API Key

Create a `.env` file in the project root:

```
Google_API_KEY=your_google_gemini_api_key
```

### 5. Run the App

```
streamlit run app.py
```

## Usage

1. Open the Streamlit app in your browser (usually at http://localhost:8501)
2. Upload your resume file or paste the text
3. Click "Parse Resume"
4. View the extracted information in JSON format

## File Structure

```
resume_parser_app/
├── app.py
├── myenv/
├── requirements.txt
└── .env
```

## Troubleshooting

- Ensure all required packages are installed in your virtual environment
- Make sure your Google API key is valid and set in `.env`
- For file upload errors, ensure the file format is supported (PDF, DOCX, TXT)

## License

MIT

## Credits

- [Streamlit](https://streamlit.io/)
- [LangChain](https://langchain.com/)
- [Google Gemini](https://ai.google.dev/)
