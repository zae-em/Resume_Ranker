"""
Skill Extractor Module
Uses spaCy NER with custom EntityRuler patterns to extract skills from resumes.
"""

from typing import Dict, List, Set, Tuple
import spacy
from spacy.pipeline import EntityRuler
import re


class SkillExtractor:
    """Extract skills from resume text using spaCy NER and custom patterns."""

    SKILL_CATEGORIES = {
        'programming_languages': [
            'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'c', 'go', 'golang',
            'rust', 'ruby', 'php', 'swift', 'kotlin', 'scala', 'r', 'matlab', 'perl',
            'lua', 'dart', 'objective-c', 'sql', 'html', 'css', 'sass', 'less', 'bash',
            'shell', 'powershell', 'groovy', 'elixir', 'haskell', 'f#', 'cobol', 'julia',
            'assembly', 'verilog', 'vhdl', 'labview', 'scratch', 'fortran', 'delphi'
        ],
        'frameworks_libraries': [
            'react', 'angular', 'vue', 'svelte', 'next.js', 'nuxt.js', 'django', 'flask',
            'fastapi', 'spring boot', 'spring', 'express.js', 'nestjs', 'ruby on rails',
            'rails', 'laravel', 'asp.net', 'tensorflow', 'pytorch', 'keras', 'scikit-learn',
            'pandas', 'numpy', 'matplotlib', 'seaborn', 'plotly', 'nltk', 'spaCy',
            'opencv', 'pillow', 'requests', 'beautifulsoup', 'selenium', 'pytest', 'unittest',
            'jest', 'mocha', 'junit', 'hibernate', 'entity framework', 'dapper',
            'lodash', 'underscore', 'jquery', 'bootstrap', 'tailwind', 'material-ui',
            'ant design', 'chakra ui', 'redux', 'mobx', 'vuex', 'rx.js', 'axios', 'fetch',
            'graphql', 'apollo', 'grpc', 'websocket', 'socket.io', 'redux-saga',
            'redux-thunk', 'qt', 'gtk', 'wxwidgets', 'winforms', 'wpf', 'electron'
        ],
        'databases': [
            'postgresql', 'mysql', 'sqlite', 'mongodb', 'redis', 'elasticsearch',
            'cassandra', 'dynamodb', 'couchdb', 'neo4j', 'influxdb', 'timescaledb',
            'mariadb', 'oracle', 'sql server', 'mssql', 'firebird', 'hive', 'presto',
            'athena', 'snowflake', 'bigquery', 'redshift', 'cosmos db', 'firebase',
            'supabase', 'prisma', 'sequelize', 'typeorm', 'mongoose', 'sqlalchemy'
        ],
        'cloud_platforms': [
            'aws', 'amazon web services', 'azure', 'google cloud', 'gcp', 'alibaba cloud',
            'ibm cloud', 'heroku', 'digitalocean', 'linode', 'vultr', 'cloudflare',
            'firebase', 'vercel', 'netlify', 'elastic beanstalk', 'lambda', 'ec2',
            's3', 'rds', 'ecs', 'eks', 'aks', 'gke', 'kubernetes', 'openshift'
        ],
        'devops_tools': [
            'docker', 'kubernetes', 'k8s', 'jenkins', 'gitlab ci', 'github actions',
            'circleci', 'travis ci', 'teamcity', 'bamboo', 'ansible', 'chef', 'puppet',
            'terraform', 'pulumi', 'cloudformation', 'vagrant', 'packer', 'consul',
            'prometheus', 'grafana', 'elk', 'elasticsearch', 'logstash', 'kibana',
            'splunk', 'datadog', 'new relic', 'nagios', 'zabbix', 'sentry', 'rollbar',
            'jira', 'confluence', 'git', 'github', 'gitlab', 'bitbucket', 'svn', 'mercurial'
        ],
        'data_tools': [
            'tableau', 'power bi', 'looker', 'qlik', 'superset', 'metabase', 'grafana',
            'excel', 'google sheets', 'airflow', 'prefect', 'dagster', 'luigi', 'dbt',
            'spark', 'hadoop', 'kafka', 'flink', 'storm', 'samza', 'hdfs', 'hive',
            'presto', 'trino', 'druid', 'pinot', 'clickhouse', 'snowflake', 'databricks',
            'jupyter', 'colab', 'kaggle', 'rstudio', 'spyder', 'anaconda', 'miniconda'
        ],
        'mobile_development': [
            'android', 'ios', 'react native', 'flutter', 'ionic', 'xamarin', 'cordova',
            'phonegap', 'native script', 'swiftui', 'jetpack compose', 'kotlin multiplatform',
            'android studio', 'xcode', 'gradle', 'cocoapods', 'swift package manager'
        ],
        'testing': [
            'selenium', 'cypress', 'playwright', 'puppeteer', 'webdriver', 'appium',
            'junit', 'testng', 'pytest', 'unittest', 'jest', 'mocha', 'chai', 'jasmine',
            'karma', 'qunit', 'rspec', 'mockito', 'powermock', 'testcontainers',
            'jasmine', 'ava', 'tape', 'supertest', 'enzyme', 'testing library'
        ],
        'soft_skills': [
            'leadership', 'communication', 'teamwork', 'problem-solving', 'critical thinking',
            'analytical thinking', 'creativity', 'adaptability', 'flexibility', 'time management',
            'organization', 'project management', 'mentoring', 'coaching', 'collaboration',
            'interpersonal skills', 'presentation skills', 'public speaking', 'negotiation',
            'conflict resolution', 'decision making', 'strategic planning', 'delegation',
            'multitasking', 'attention to detail', 'self-motivated', 'goal-oriented',
            'customer service', 'client relations', 'stakeholder management', 'agile',
            'scrum', 'kanban', 'waterfall', 'lean', 'six sigma', 'itil'
        ],
        'concepts_practices': [
            'agile', 'scrum', 'kanban', 'devops', 'ci/cd', 'tdd', 'bdd', 'pair programming',
            'code review', 'refactoring', 'design patterns', 'solid principles', 'dry',
            'kiss', 'clean code', 'microservices', 'monolith', 'soa', 'serverless',
            'event-driven', 'cqrs', 'event sourcing', 'domain-driven design', 'restful api',
            'graphql', 'soap', 'grpc', 'webhook', 'oauth', 'jwt', 'sso', 'saml',
            'authentication', 'authorization', 'encryption', 'hashing', 'ssl/tls', 'https',
            'cross-site scripting', 'sql injection', 'csrf', 'xss', 'cors', 'csp'
        ],
        'methodologies': [
            'agile', 'scrum', 'kanban', 'lean', 'waterfall', 'extreme programming',
            'feature-driven development', 'test-driven development', 'behavior-driven',
            'devops', 'continuous integration', 'continuous deployment', 'ci/cd',
            'version control', 'code review', 'pair programming', 'mob programming'
        ],
        'security': [
            'owasp', 'security audit', 'penetration testing', 'vulnerability assessment',
            'incident response', 'forensics', 'malware analysis', 'threat modeling',
            'security architecture', 'identity management', 'access control', 'encryption',
            'firewall', 'ids', 'ips', 'siem', 'soc', 'vpn', 'zero trust'
        ]
    }

    def __init__(self, model_name: str = 'en_core_web_sm'):
        """
        Initialize the skill extractor.

        Args:
            model_name: spaCy model to use (default: en_core_web_sm)
        """
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            raise ImportError(
                f"spaCy model '{model_name}' not found. "
                f"Install it with: python -m spacy download {model_name}"
            )

        # Add EntityRuler if not already present
        if 'entity_ruler' not in self.nlp.pipe_names:
            ruler = self.nlp.add_pipe('entity_ruler', before='ner')
            ruler.add_patterns(self._create_skill_patterns())
        else:
            ruler = self.nlp.get_pipe('entity_ruler')
            ruler.add_patterns(self._create_skill_patterns())

    def _create_skill_patterns(self) -> List[Dict]:
        """Create spaCy EntityRuler patterns from skill lists."""
        patterns = []

        for category, skills in self.SKILL_CATEGORIES.items():
            for skill in skills:
                patterns.append({
                    'label': 'SKILL',
                    'pattern': skill.lower(),
                    'kwargs': {'category': category}
                })

        return patterns

    def extract_skills(self, text: str) -> Dict[str, List[str]]:
        """
        Extract skills from text and categorize them.

        Args:
            text: Resume or job description text

        Returns:
            Dictionary with categories as keys and lists of skills as values
        """
        doc = self.nlp(text.lower())

        extracted = {category: set() for category in self.SKILL_CATEGORIES.keys()}

        for ent in doc.ents:
            if ent.label_ == 'SKILL':
                skill_text = ent.text.strip()

                # Find which category this skill belongs to
                for category, skills in self.SKILL_CATEGORIES.items():
                    if skill_text in skills or skill_text.replace(' ', '_') in skills:
                        extracted[category].add(skill_text)
                        break
                    # Also check for partial matches for multi-word skills
                    for skill in skills:
                        if skill in skill_text or skill_text in skill:
                            if len(skill) > 3:  # Avoid very short matches
                                extracted[category].add(skill)
                                break

        # Convert sets to sorted lists
        return {k: sorted(list(v)) for k, v in extracted.items()}

    def extract_all_skills(self, text: str) -> Set[str]:
        """
        Extract all skills without categorization.

        Args:
            text: Resume or job description text

        Returns:
            Set of all matched skills
        """
        categorized = self.extract_skills(text)
        all_skills = set()

        for skills in categorized.values():
            all_skills.update(skills)

        return all_skills

    def get_skill_match_score(
        self,
        resume_text: str,
        job_description_text: str
    ) -> Tuple[float, Dict[str, List[str]]]:
        """
        Calculate skill match score between resume and job description.

        Args:
            resume_text: Resume text
            job_description_text: Job description text

        Returns:
            Tuple of (score, matched_skills_dict)
        """
        jd_skills = self.extract_all_skills(job_description_text)
        resume_skills = self.extract_all_skills(resume_text)

        if not jd_skills:
            return 0.0, {}

        matched = jd_skills.intersection(resume_skills)
        score = len(matched) / len(jd_skills) if jd_skills else 0.0

        # Get categorized matches
        jd_categorized = self.extract_skills(job_description_text)
        resume_categorized = self.extract_skills(resume_text)

        matched_categorized = {}
        for category, skills in jd_categorized.items():
            if skills:
                matched_in_category = set(skills).intersection(resume_categorized.get(category, set()))
                if matched_in_category:
                    matched_categorized[category] = sorted(list(matched_in_category))

        return score, matched_categorized

    def get_skill_summary(self, text: str) -> Dict:
        """
        Get a summary of skills in the text with counts by category.

        Args:
            text: Resume or job description text

        Returns:
            Dictionary with category names, skill lists, and counts
        """
        categorized = self.extract_skills(text)

        summary = {}
        total_count = 0

        for category, skills in categorized.items():
            if skills:
                summary[category] = {
                    'skills': skills,
                    'count': len(skills),
                    'display_name': category.replace('_', ' ').title()
                }
                total_count += len(skills)

        summary['total'] = total_count

        return summary


def extract_candidate_name(text: str, nlp) -> str:
    """
    Extract candidate name from resume header.

    Args:
        text: Resume text
        nlp: spaCy NLP model

    Returns:
        Extracted name or "Unknown"
    """
    header = text[:500]

    try:
        doc = nlp(header)

        for ent in doc.ents:
            if ent.label_ == 'PERSON' and len(ent.text.split()) >= 2:
                return ent.text.strip()
    except Exception:
        pass

    return "Unknown"
