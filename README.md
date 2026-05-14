# Resume Screening & Ranking System

An AI-powered resume screening system that scores and ranks candidate resumes against job descriptions using semantic similarity and skill matching.

## Features

- **Semantic Scoring** (70%): Uses sentence transformers to measure contextual similarity between resumes and job descriptions
- **Skill Matching** (30%): Extracts and matches 200+ technical and soft skills using spaCy NER
- **Multiple Format Support**: Parses both PDF and DOCX resume files
- **CLI Interface**: Fast terminal-based ranking with rich output formatting
- **Web UI**: Streamlit-based interface for interactive analysis
- **Candidate Name Extraction**: Automatically extracts candidate names from resumes
- **Export Options**: Save results as CSV or JSON

## How It Works

The scoring system uses a weighted formula:

```
Final Score = 0.7 × Semantic Similarity + 0.3 × Skill Match
```

- **Semantic Similarity**: Computed using cosine similarity between resume and job description embeddings (all-MiniLM-L6-v2)
- **Skill Match**: Ratio of job description skills found in the resume

## Project Structure

```
resume_ranker/
├── app.py                  # Streamlit web interface
├── pipeline.py             # Main orchestration and CLI entry point
├── resume_parser.py        # PDF/DOCX text extraction
├── skill_extractor.py      # spaCy NER + 200+ skill patterns
├── semantic_ranker.py      # Sentence transformer ranking
├── generate_samples.py     # Sample data generator
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── sample_data/
    ├── resumes/           # Sample resume files
    └── job_description.txt # Sample job description
```

## Installation

### 1. Clone or navigate to the project directory

```bash
cd resume_ranker
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Download spaCy language model

```bash
python -m spacy download en_core_web_sm
```

For better accuracy (slower but more precise):

```bash
python -m spacy download en_core_web_lg
```

## Usage

### Generate Sample Data (Optional)

To create sample resumes and job descriptions for testing:

```bash
python generate_samples.py
```

This creates a `sample_data/` folder with 10 fake resumes and a job description for a Senior ML Engineer position.

### CLI Mode

Run the pipeline from command line:

```bash
python pipeline.py --jd sample_data/job_description.txt --resumes sample_data/resumes/
```

Options:
- `--jd`: Path to job description file or text
- `--resumes`: Path to folder containing resume files
- `--output`: Output CSV path (default: results.csv)
- `--spacy-model`: spaCy model name (default: en_core_web_sm)
- `--embedding-model`: Sentence transformer model (default: all-MiniLM-L6-v2)
- `--no-display`: Skip rich table display

Example with custom output:

```bash
python pipeline.py --jd job.txt --resumes ./my_resumes/ --output rankings.csv
```

### Streamlit Web Interface

Launch the interactive web UI:

```bash
streamlit run app.py
```

The web interface allows you to:
- Upload job descriptions (paste text or upload file)
- Upload multiple resume files (PDF/DOCX)
- View ranked results with interactive charts
- Download results as CSV or JSON
- Expand details for each candidate

### Using as a Python Module

```python
from pipeline import ResumeRankingPipeline

# Initialize pipeline
pipeline = ResumeRankingPipeline()

# Run analysis
results_df = pipeline.run(
    resumes_folder='./resumes/',
    job_description='./job_description.txt',
    output_path='results.csv'
)

# Display results
pipeline.display_results(results_df)
```

## Skill Categories

The system recognizes skills in these categories:

- **Programming Languages**: Python, Java, JavaScript, C++, Go, Rust, etc.
- **Frameworks & Libraries**: React, Django, TensorFlow, PyTorch, Spring, etc.
- **Databases**: PostgreSQL, MongoDB, Redis, Elasticsearch, etc.
- **Cloud Platforms**: AWS, Azure, GCP, Kubernetes, Docker, etc.
- **DevOps Tools**: Jenkins, GitLab CI, Ansible, Terraform, etc.
- **Data Tools**: Tableau, Airflow, Spark, Kafka, Jupyter, etc.
- **Mobile Development**: React Native, Flutter, Android, iOS, etc.
- **Testing**: Selenium, Cypress, JUnit, pytest, etc.
- **Soft Skills**: Leadership, communication, teamwork, etc.
- **Concepts & Practices**: Agile, DevOps, CI/CD, microservices, etc.

## Requirements

- Python 3.10+
- Internet connection (first run only, to download sentence transformer model)

## Troubleshooting

### "spaCy model not found" error

Run:
```bash
python -m spacy download en_core_web_sm
```

### "Failed to load model" error

Make sure you have an internet connection for the first run to download the sentence transformer model. The model will be cached locally after the first download.

### PDF parsing issues

Some PDFs may be image-based or scanned. The system works best with text-based PDFs. For scanned documents, consider using OCR tools first.

### Low scores on good resumes

- Check that the job description is detailed and includes relevant skills
- Ensure resumes are in text-based format (not images)
- Try using `en_core_web_lg` for better NER accuracy
- Review the matched skills list to see what was detected

## Performance

- **First run**: ~30 seconds (downloads models)
- **Subsequent runs**: ~2-5 seconds per resume
- **Batch processing**: Faster when processing multiple resumes

## License

This project is provided as-is for educational and commercial use.

## Contributing

Feel free to extend the system with:
- Additional skill patterns
- Support for more document formats (RTF, ODT, etc.)
- Additional sentence transformer models
- Multi-language support
- Resume template detection
- Experience extraction and matching
