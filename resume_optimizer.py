import os
import argparse
import json
import requests
from pathlib import Path
from typing import Optional
import PyPDF2
from docx import Document
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ResumeOptimizer:
    def __init__(self, model_name: str = "mistral"):
        self.ollama_url = "http://localhost:11434/api/generate"
        self.model_name = model_name
        
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from a PDF file."""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
        return text

    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from a DOCX file."""
        doc = Document(file_path)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])

    def extract_text_from_txt(self, file_path: str) -> str:
        """Extract text from a plain text file."""
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()

    def extract_resume_text(self, resume_path: str) -> str:
        """Extract text from resume file based on its extension."""
        file_extension = Path(resume_path).suffix.lower()
        
        if file_extension == '.pdf':
            return self.extract_text_from_pdf(resume_path)
        elif file_extension == '.docx':
            return self.extract_text_from_docx(resume_path)
        elif file_extension == '.txt':
            return self.extract_text_from_txt(resume_path)
        else:
            raise ValueError("Unsupported file format. Please use PDF, DOCX, or TXT files.")

    def get_resume_suggestions(self, resume_text: str, job_description: str) -> str:
        """Get AI-powered suggestions for resume optimization using Ollama."""
        prompt = f"""As an expert resume reviewer, analyze the following resume against the job description and provide specific suggestions for improvement. Focus on:
1. Skills alignment
2. Experience relevance
3. Keywords to include
4. Format and presentation
5. Specific improvements for each section

Resume:
{resume_text}

Job Description:
{job_description}

Provide detailed, actionable suggestions in a clear, structured format."""

        try:
            response = requests.post(
                self.ollama_url,
                json={
                    "model": self.model_name,
                    "prompt": prompt,
                    "stream": False
                }
            )
            response.raise_for_status()
            return response.json()["response"]
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error communicating with Ollama server: {str(e)}")

def main():
    parser = argparse.ArgumentParser(description="Optimize your resume for a specific job posting")
    parser.add_argument("--resume", required=True, help="Path to your resume file (PDF, DOCX, or TXT)")
    parser.add_argument("--job_description", required=True, help="Path to the job description text file")
    parser.add_argument("--model", default="llama2", help="Ollama model to use (default: llama2)")
    
    args = parser.parse_args()
    
    optimizer = ResumeOptimizer(model_name=args.model)
    
    try:
        # Extract resume text
        resume_text = optimizer.extract_resume_text(args.resume)
        
        # Read job description
        with open(args.job_description, 'r') as file:
            job_description = file.read()
        
        # Get suggestions
        suggestions = optimizer.get_resume_suggestions(resume_text, job_description)
        
        # Print suggestions
        print("\n=== Resume Optimization Suggestions ===\n")
        print(suggestions)
        
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main() 