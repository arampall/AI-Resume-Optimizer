# AI Resume Optimizer v1.0.0
Note: This project is vive coded using cursor

A web-based tool that uses AI to analyze your resume against job descriptions and provides specific suggestions for improvement. The tool helps you tailor your resume to better match job requirements and increase your chances of getting interviews.

## Features

- Web-based interface for easy use
- Supports multiple file formats (PDF, DOCX, TXT)
- Uses local AI processing with Ollama
- Provides detailed, actionable suggestions
- Real-time analysis and feedback
- Clean, modern UI with responsive design

## Technical Stack

- Backend: Python/Flask
- Frontend: HTML, Tailwind CSS, JavaScript
- AI: Ollama (Mistral/Llama2)
- File Processing: PyPDF2, python-docx

## Prerequisites

- Python 3.8+
- Ollama installed and running locally
- Virtual environment (recommended)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd resume-builder
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Pull the required Ollama model:
   ```bash
   ollama pull mistral  # or llama2
   ```

## Usage

1. Start the Flask application:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5001
   ```

3. In the web interface:
   - Upload your resume (PDF, DOCX, or TXT)
   - Upload the job description (PDF, DOCX, or TXT)
   - Select the AI model (Mistral or Llama2)
   - Click "Analyze Resume"

4. Review the suggestions provided by the AI

## File Structure

```
resume-builder/
├── app.py              # Flask application
├── resume_optimizer.py # Core resume analysis logic
├── requirements.txt    # Python dependencies
├── static/            # Static files (CSS)
├── templates/         # HTML templates
├── uploads/          # Temporary file storage
└── VERSION           # Version information
```

## Supported File Formats

- Resume: PDF, DOCX, TXT
- Job Description: PDF, DOCX, TXT

## AI Models

The tool supports two AI models:
- Mistral (default, recommended for most use cases)
- Llama2 (alternative option)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Version History

### v1.0.0 (Current Release)
- Initial release
- Web-based interface
- Support for multiple file formats
- Integration with Ollama AI
- Detailed resume analysis and suggestions 