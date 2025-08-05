from flask import Flask, render_template, request, jsonify
import os
from resume_optimizer import ResumeOptimizer
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = Flask(__name__, static_url_path='/static')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    try:
        logger.info("Rendering index page")
        return render_template('index.html')
    except Exception as e:
        logger.error(f"Error rendering index page: {str(e)}")
        return str(e), 500

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        logger.info("Starting resume analysis")
        
        # Get the model choice
        model = request.form.get('model', 'mistral')
        logger.info(f"Selected model: {model}")
        
        # Initialize resume optimizer with correct parameter name
        optimizer = ResumeOptimizer(model_name=model)
        
        # Get resume content
        resume_text = None
        if 'resume' in request.files and request.files['resume'].filename:
            resume_file = request.files['resume']
            resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume_file.filename)
            resume_file.save(resume_path)
            resume_text = optimizer.extract_resume_text(resume_path)
            os.remove(resume_path)  # Clean up
        elif 'resume_text' in request.form:
            resume_text = request.form['resume_text']
        
        if not resume_text:
            return jsonify({'error': 'No resume content provided'}), 400
        
        # Get job description content
        job_description_text = None
        if 'job_description' in request.files and request.files['job_description'].filename:
            job_file = request.files['job_description']
            job_path = os.path.join(app.config['UPLOAD_FOLDER'], job_file.filename)
            job_file.save(job_path)
            job_description_text = optimizer.extract_resume_text(job_path)
            os.remove(job_path)  # Clean up
        elif 'job_description_text' in request.form:
            job_description_text = request.form['job_description_text']
        
        if not job_description_text:
            return jsonify({'error': 'No job description content provided'}), 400
        
        # Get suggestions
        logger.info("Getting suggestions from AI")
        suggestions = optimizer.get_resume_suggestions(resume_text, job_description_text)
        logger.info("Successfully got suggestions")
        
        return jsonify({'suggestions': suggestions})
    
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    logger.info("Starting Flask application")
    logger.info(f"Static folder: {app.static_folder}")
    logger.info(f"Template folder: {app.template_folder}")
    app.run(debug=True, host='0.0.0.0', port=5001) 