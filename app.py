# Step1: Imports 
import os
import json
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.prompts import PromptTemplate
from langchain.chains.llm import LLMChain
from langchain_core.output_parsers.json import JsonOutputParser

# Config /LLM
load_dotenv()
GOOGLE_API_KEY = os.getenv("Google_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("Google API Key is not set in the environment variables.")

llm = ChatGoogleGenerativeAI(model = 'gemini-1.5-flash', google_api_key=GOOGLE_API_KEY)
PROMPT_TEMPLATE  = """
You are an expert resume parser.Given the resume text, extract the following fields and return as JSON object:
{{
  "Name": "<Name>",
  "Email": "<Email>",
  "Phone": "<Phone>",
  "Skills": ["<Skill1>", "<Skill2>...."],
  "Experience": [
    {{
      "Job Title": "<Job Title>",
      "Company": "<Company>",
      "Duration": "<Duration>"
    }},
    ...
  ]
    "Education": [
        {{
        "Degree": "<Degree>",
        "Institution": "<Institution>",
        "Year": "<Year>"
        }},
        ...
    ]'
    "Projects": [
        {{
        "Name": "<Project Name>",
        "Description": "<Project Description>",
        "Technologies": ["<Tech1>", "<Tech2>"]
        }},
        ...
    ]
    "Certifications": [
        {{
        "Name": "<Certification Name>",
        "Authority": "<Certification Authority>",
        "Year": "<Year>"
        }},
        ...
    ]
    "Languages": [
        {{
        "Language": "<Language>",
        "Proficiency": "<Proficiency>"
        }},
        ...
    ]
}}

Rules:
- if a field is not present in the resume, it should be omitted from the JSON response.
- return only valid json with no extra fields or metadata.
- the JSON keys must match the field names exactly as they appear in the resume.
- keep lists as arrays, and keep experience, education, projects, certifications, and languages as arrays of short strings.

Resume text:
{resume_text}
"""
prompt = PromptTemplate(template = PROMPT_TEMPLATE, input_variables=["resume_text"])

# Helpers
import tempfile

def extract_text_from_file(uploaded_file):
    suffix = os.path.splitext(uploaded_file.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    try:
        if suffix == ".pdf":
            loader = PyPDFLoader(tmp_path)
            pages = loader.load()
            return "\n".join([page.page_content for page in pages])
        elif suffix == ".docx":
            loader = Docx2txtLoader(tmp_path)
            return loader.load()[0].page_content
        elif suffix == ".txt":
            loader = TextLoader(tmp_path)
            return loader.load()[0].page_content
        else:
            return None
    finally:
        os.remove(tmp_path)

# Streamlit UI
def main():
    st.set_page_config(page_title="Resume Parser", page_icon=":mag_right:", layout="centered")
    st.title("LLM Powered Resume Parser App")
    st.write("Upload your resume or paste the text below.")
    uploaded_file = st.file_uploader("Upload Resume (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"])
    resume_text = ""
    if uploaded_file:
        resume_text = extract_text_from_file(uploaded_file)
        if resume_text:
            st.success("Resume text extracted!")
            st.text_area("Extracted Resume Text", value=resume_text, height=200)
        else:
            st.error("Could not extract text from the uploaded file.")
    else:
        resume_text = st.text_area("Paste your resume text here:")

    if st.button("Parse Resume") and resume_text:
        with st.spinner("Parsing..."):
            chain = LLMChain(llm=llm, prompt=prompt)
            result = chain.run(resume_text=resume_text)
            try:
                parsed = json.loads(result)
                st.json(parsed)
            except Exception:
                st.error("Could not parse response as JSON. Raw output:")
                st.text(result)

# python mai
if __name__ == "__main__":
    main()