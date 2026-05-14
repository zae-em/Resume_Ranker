"""
Sample Data Generator
Creates fake resumes and job descriptions for testing the resume ranking system.
"""

import os
from pathlib import Path


# Sample job description for Senior ML Engineer
JOB_DESCRIPTION_ML = """
Senior Machine Learning Engineer

Position Overview
We are seeking an experienced Senior Machine Learning Engineer to join our growing AI/ML team. You will be responsible for designing, implementing, and deploying machine learning models at scale.

Requirements
- 5+ years of experience in machine learning and data science
- Strong proficiency in Python, TensorFlow, PyTorch, and scikit-learn
- Experience with deep learning, neural networks, and NLP
- Knowledge of cloud platforms (AWS, GCP, or Azure)
- Familiarity with MLOps tools like Docker, Kubernetes, and MLflow
- Experience with big data technologies: Spark, Kafka, and Hadoop
- Strong understanding of data structures, algorithms, and software engineering principles
- Experience with SQL and NoSQL databases (PostgreSQL, MongoDB)
- Excellent problem-solving and communication skills
- Bachelor's or Master's degree in Computer Science, ML, or related field

Responsibilities
- Design and implement ML pipelines for production systems
- Collaborate with data engineers and software developers
- Optimize model performance and deploy to production
- Mentor junior team members and conduct code reviews
- Stay current with latest ML research and technologies

Nice to Have
- PhD in Machine Learning or related field
- Experience with computer vision and OpenCV
- Knowledge of recommendation systems
- Published research papers or contributions to open-source projects
"""


# Sample resumes
RESUMES = [
    {
        "filename": "sarah_chen_ml_engineer.txt",
        "name": "Sarah Chen",
        "content": """
Sarah Chen
Senior Machine Learning Engineer
sarah.chen@email.com | (555) 123-4567 | LinkedIn: sarah-chen-ml

Summary
Experienced Machine Learning Engineer with 6 years of experience in developing and deploying production ML systems. Strong expertise in deep learning, NLP, and computer vision.

Skills
Programming: Python, Java, C++, SQL, JavaScript
ML/DL: TensorFlow, PyTorch, Keras, scikit-learn, OpenCV, NLTK, spaCy
Cloud: AWS (SageMaker, EC2, S3), GCP (Vertex AI)
Tools: Docker, Kubernetes, Git, Jenkins, MLflow, Airflow
Databases: PostgreSQL, MongoDB, Redis, Elasticsearch
Big Data: Apache Spark, Kafka, Hadoop

Experience
Senior ML Engineer | TechCorp Inc. | 2021 - Present
- Led development of recommendation system serving 10M+ users
- Deployed PyTorch models using Kubernetes and Docker
- Built NLP pipeline for sentiment analysis using spaCy and TensorFlow
- Optimized model inference reducing latency by 60%
- Mentored team of 3 junior engineers

Machine Learning Engineer | DataDriven Solutions | 2018 - 2021
- Developed computer vision models for defect detection
- Implemented ML pipelines using Apache Spark and Kafka
- Built REST APIs using FastAPI for model serving
- Collaborated with data engineering team on data infrastructure

Data Analyst | StartupXYZ | 2017 - 2018
- Analyzed customer data using Python and pandas
- Created dashboards using Tableau
- Built predictive models for churn prediction

Education
Master of Science in Computer Science, Stanford University | 2017
Bachelor of Science in Mathematics, UC Berkeley | 2015

Certifications
- AWS Certified Machine Learning Specialist
- TensorFlow Developer Certificate
"""
    },
    {
        "filename": "michael_rodriguez_backend.txt",
        "name": "Michael Rodriguez",
        "content": """
Michael Rodriguez
Senior Backend Developer
mike.rodriguez@email.com | (555) 234-5678

Summary
Senior Backend Developer with 8 years of experience building scalable APIs and microservices. Passionate about clean code and system design.

Skills
Programming: Java, Python, Go, JavaScript, TypeScript
Frameworks: Spring Boot, Django, Express.js, React
Databases: PostgreSQL, MySQL, Redis, MongoDB
Cloud: AWS, Docker, Kubernetes
Tools: Git, Jenkins, Ansible, Terraform
Architecture: Microservices, RESTful APIs, GraphQL

Experience
Senior Backend Developer | CloudScale | 2019 - Present
- Architected microservices handling 1M+ requests per day
- Built RESTful APIs using Spring Boot and Java
- Implemented caching layer using Redis
- Deployed services with Kubernetes and Docker
- Led team of 5 developers

Software Engineer | Enterprise Solutions | 2016 - 2019
- Developed enterprise applications using Java and Spring
- Built internal tools for operations team
- Participated in agile/scrum development process

Education
Bachelor of Science in Computer Science, UT Austin | 2016

Certifications
- AWS Certified Solutions Architect
- Oracle Java Professional
"""
    },
    {
        "filename": "emily_watson_data_analyst.txt",
        "name": "Emily Watson",
        "content": """
Emily Watson
Data Analyst
emily.watson@email.com | (555) 345-6789

Summary
Detail-oriented Data Analyst with 4 years of experience in business intelligence and data visualization. Strong SQL and Excel skills.

Skills
Analysis: SQL, Excel, Tableau, Power BI
Programming: Python (pandas, numpy), R
Databases: PostgreSQL, MySQL, Snowflake
Tools: Jupyter, Google Analytics

Experience
Data Analyst | RetailCo | 2021 - Present
- Created dashboards in Tableau for executive reporting
- Wrote SQL queries for data extraction and analysis
- Automated reporting using Python and pandas
- Collaborated with marketing team on campaign analysis

Junior Data Analyst | StartupInc | 2019 - 2021
- Built Excel models for financial forecasting
- Created Power BI reports for sales team
- Assisted with data cleaning and validation

Education
Bachelor of Business Administration, University of Michigan | 2019
"""
    },
    {
        "filename": "david_kim_ml_engineer.txt",
        "name": "David Kim",
        "content": """
David Kim
Machine Learning Engineer
david.kim@email.com | (555) 456-7890

Summary
Machine Learning Engineer with 4 years of experience in production ML systems. Focus on MLOps and model deployment.

Skills
Programming: Python, SQL, Bash
ML: TensorFlow, PyTorch, scikit-learn, XGBoost
MLOps: MLflow, Airflow, Docker, Kubernetes
Cloud: AWS, GCP
Databases: PostgreSQL, MongoDB
Tools: Git, CI/CD, Jenkins

Experience
Machine Learning Engineer | MLStartup | 2021 - Present
- Deployed ML models using FastAPI and Docker
- Built training pipelines with Airflow
- Set up model monitoring with MLflow
- Optimized model performance for production

Data Scientist | Analytics Corp | 2019 - 2021
- Built predictive models using scikit-learn
- Analyzed customer data using SQL and Python
- Created reports for stakeholders

Education
Master of Science in Data Science, Columbia University | 2019
Bachelor of Science in Statistics, UCLA | 2017
"""
    },
    {
        "filename": "lisa_anderson_fullstack.txt",
        "name": "Lisa Anderson",
        "content": """
Lisa Anderson
Full Stack Developer
lisa.anderson@email.com | (555) 567-8901

Summary
Full Stack Developer with 5 years of experience building web applications. Proficient in React and Node.js.

Skills
Frontend: React, Angular, Vue.js, TypeScript, JavaScript
Backend: Node.js, Express, Python, Django
Databases: PostgreSQL, MongoDB, Redis
Cloud: AWS, Heroku
Tools: Git, Webpack, Jest

Experience
Full Stack Developer | WebTech Solutions | 2020 - Present
- Built React frontend for e-commerce platform
- Developed Node.js REST APIs
- Implemented authentication using JWT
- Deployed applications to AWS

Junior Developer | CodeAgency | 2018 - 2020
- Built responsive web pages using React
- Collaborated with designers on UI/UX
- Fixed bugs and added features

Education
Bachelor of Science in Computer Science, Georgia Tech | 2018
"""
    },
    {
        "filename": "james_patrick_senior_ml.txt",
        "name": "James Patrick",
        "content": """
James Patrick
Senior Machine Learning Engineer
james.patrick@email.com | (555) 678-9012

Summary
Senior ML Engineer with 7 years of experience in deep learning and NLP. PhD in Machine Learning with published research.

Skills
Programming: Python, C++, Java, R
ML/DL: TensorFlow, PyTorch, Keras, scikit-learn, spaCy, Hugging Face
NLP: BERT, GPT, transformers, text classification
Cloud: AWS, GCP, Azure
MLOps: Docker, Kubernetes, MLflow, Kubeflow
Big Data: Spark, Kafka, Dask
Research: PyTorch, experiment tracking, A/B testing

Experience
Senior ML Engineer | AI Research Lab | 2020 - Present
- Developed transformer models for document understanding
- Deployed models using Kubernetes and MLflow
- Led research initiatives on efficient transformers
- Published paper on model compression at NeurIPS
- Mentored team of PhD students

Machine Learning Scientist | TechResearch | 2017 - 2020
- Conducted research on reinforcement learning
- Built NLP models for question answering
- Collaborated with engineering team on productization

Graduate Research Assistant | MIT | 2014 - 2017
- Researched deep learning for computer vision
- Published 3 papers at top conferences
- Developed course materials for ML classes

Education
PhD in Computer Science, MIT | 2017
Master of Science in Computer Science, Stanford | 2014
Bachelor of Science in Computer Science, Carnegie Mellon | 2012

Publications
- "Efficient Transformers for Long Documents", NeurIPS 2021
- "Visual Question Answering with Attention", CVPR 2019
- "Deep Learning for Medical Imaging", MICCAI 2018

Certifications
- AWS Certified Machine Learning Specialty
- Google Professional ML Engineer
"""
    },
    {
        "filename": "rachel_green_software.txt",
        "name": "Rachel Green",
        "content": """
Rachel Green
Software Engineer
rachel.green@email.com | (555) 789-0123

Summary
Software Engineer with 3 years of experience in web development. Learning machine learning on the side.

Skills
Programming: JavaScript, Python, HTML, CSS
Frameworks: React, Express, Django
Databases: PostgreSQL, MongoDB
Tools: Git, VS Code, Postman
Learning: TensorFlow, pandas, numpy

Experience
Software Engineer | NewTech Startup | 2021 - Present
- Built React frontend for SaaS product
- Developed Express APIs for backend
- Worked with PostgreSQL database
- Participated in code reviews and agile meetings

Junior Developer | WebAgency | 2020 - 2021
- Built websites using HTML, CSS, JavaScript
- Fixed bugs and maintained existing code
- Learned React on the job

Education
Bachelor of Science in Computer Science, Boston University | 2020
"""
    },
    {
        "filename": "alex_thompson_data_science.txt",
        "name": "Alex Thompson",
        "content": """
Alex Thompson
Data Scientist
alex.thompson@email.com | (555) 890-1234

Summary
Data Scientist with 5 years of experience in analytics and modeling. Strong statistics background.

Skills
Programming: Python, R, SQL
ML: scikit-learn, XGBoost, LightGBM
Statistics: regression, hypothesis testing, A/B testing
Visualization: Matplotlib, Seaborn, Plotly
Tools: Jupyter, Git, Docker
Databases: PostgreSQL, Redshift, Snowflake

Experience
Data Scientist | Analytics Pro | 2020 - Present
- Built customer churn prediction models
- Designed and analyzed A/B tests
- Created reports using Python and SQL
- Presented findings to stakeholders

Senior Data Analyst | DataCorp | 2018 - 2020
- Analyzed business metrics and trends
- Built dashboards using Plotly
- Wrote complex SQL queries
- Automated reporting processes

Education
Master of Science in Statistics, University of Chicago | 2018
Bachelor of Science in Mathematics, Northwestern | 2016
"""
    },
    {
        "filename": "maria_garcia_devops.txt",
        "name": "Maria Garcia",
        "content": """
Maria Garcia
DevOps Engineer
maria.garcia@email.com | (555) 901-2345

Summary
DevOps Engineer with 6 years of experience in cloud infrastructure and automation.

Skills
Cloud: AWS, GCP, Azure
Containers: Docker, Kubernetes, ECS
CI/CD: Jenkins, GitLab CI, GitHub Actions
Tools: Terraform, Ansible, Helm
Languages: Python, Bash, Go
Monitoring: Prometheus, Grafana, ELK

Experience
Senior DevOps Engineer | CloudFirst | 2020 - Present
- Managed Kubernetes clusters for production
- Built CI/CD pipelines using Jenkins
- Automated infrastructure with Terraform
- Set up monitoring with Prometheus and Grafana

DevOps Engineer | InfraTech | 2017 - 2020
- Deployed applications using Docker
- Implemented GitLab CI for automated testing
- Managed AWS resources
- On-call rotation for production issues

Education
Bachelor of Science in Computer Engineering, Purdue | 2017

Certifications
- AWS Certified DevOps Engineer Professional
- Kubernetes Administrator (CKA)
- HashiCorp Terraform Associate
"""
    },
    {
        "filename": "tom_harrison_entry_level.txt",
        "name": "Tom Harrison",
        "content": """
Tom Harrison
Recent Graduate
tom.harrison@email.com | (555) 012-3456

Summary
Recent Computer Science graduate with internship experience. Eager to learn and contribute.

Skills
Programming: Python, Java, JavaScript
Web: HTML, CSS, React
Tools: Git, VS Code, Linux
Databases: MySQL, MongoDB
Coursework: Data Structures, Algorithms, Databases

Education
Bachelor of Science in Computer Science, Virginia Tech | 2023
GPA: 3.7

Experience
Software Engineering Intern | TechStartup | Summer 2022
- Developed features for web application using React
- Wrote unit tests using Jest
- Participated in agile standups and sprint planning
- Learned about CI/CD processes

Teaching Assistant | Virginia Tech | 2021 - 2022
- Assisted with Data Structures course
- Held office hours for students
- Graded assignments and exams

Projects
- Built personal website using React
- Created web scraper with Python
- Developed simple game with JavaScript

Certifications
- AWS Cloud Practitioner
"""
    }
]


def create_sample_data(output_dir: str = "sample_data") -> None:
    """
    Create sample resumes and job descriptions.

    Args:
        output_dir: Directory to create sample data in
    """
    base_path = Path(output_dir)
    resumes_dir = base_path / "resumes"

    # Create directories
    resumes_dir.mkdir(parents=True, exist_ok=True)

    # Write job description
    jd_path = base_path / "job_description.txt"
    with open(jd_path, 'w', encoding='utf-8') as f:
        f.write(JOB_DESCRIPTION_ML.strip())

    print(f"Created: {jd_path}")

    # Write resumes
    for resume in RESUMES:
        resume_path = resumes_dir / resume["filename"]
        with open(resume_path, 'w', encoding='utf-8') as f:
            f.write(resume["content"].strip())
        print(f"Created: {resume_path}")

    print(f"\n[OK] Generated {len(RESUMES)} sample resumes and 1 job description")
    print(f"Location: {base_path.absolute()}")
    print("\nTo test the system, run:")
    print(f'  python pipeline.py --jd "{jd_path}" --resumes "{resumes_dir}"')


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description='Generate sample resume and job description data'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='sample_data',
        help='Output directory for sample data'
    )

    args = parser.parse_args()

    create_sample_data(args.output_dir)


if __name__ == '__main__':
    main()
