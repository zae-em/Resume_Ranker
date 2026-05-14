"""
Streamlit Web Interface for Resume Ranking System
"""

import streamlit as st
import pandas as pd
from io import BytesIO
import tempfile
from pathlib import Path

from pipeline import ResumeRankingPipeline


st.set_page_config(
    page_title="Resume Screening & Ranking System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Resume Screening & Ranking System")
st.markdown("""
Upload a job description and multiple resumes to get an AI-powered ranking based on:
- **Semantic Similarity** (70%): How well the resume matches the job description context
- **Skill Matching** (30%): How many required skills are present in the resume
""")

st.sidebar.header("Settings")

# Settings
spacy_model = st.sidebar.selectbox(
    "spaCy Model",
    ["en_core_web_sm", "en_core_web_lg"],
    index=0,
    help="en_core_web_lg is more accurate but slower"
)

embedding_model = st.sidebar.text_input(
    "Sentence Transformer Model",
    value="all-MiniLM-L6-v2",
    help="Default is fast and accurate. Use larger models for better accuracy."
)

# Session state for results
if 'results_df' not in st.session_state:
    st.session_state.results_df = None
if 'pipeline' not in st.session_state:
    st.session_state.pipeline = None

# Initialize pipeline button
if st.sidebar.button("Initialize AI Models"):
    with st.sidebar:
        with st.spinner("Loading AI models (this may take a minute)..."):
            try:
                st.session_state.pipeline = ResumeRankingPipeline(
                    spacy_model=spacy_model,
                    embedding_model=embedding_model
                )
                st.success("Models loaded successfully!")
            except Exception as e:
                st.error(f"Error loading models: {str(e)}")
                st.info("Make sure you've installed spaCy model: python -m spacy download en_core_web_sm")

# Main content in columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("Job Description")
    jd_input = st.text_area(
        "Paste the job description here:",
        height=300,
        placeholder="Paste the complete job description here including requirements, responsibilities, and qualifications..."
    )

    jd_file = st.file_uploader(
        "Or upload job description file:",
        type=['txt', 'md'],
        key='jd_upload'
    )

with col2:
    st.subheader("Resumes")
    resume_files = st.file_uploader(
        "Upload resume files (PDF or DOCX):",
        type=['pdf', 'docx'],
        accept_multiple_files=True,
        help="You can select multiple files at once"
    )

    if resume_files:
        st.write(f"📎 {len(resume_files)} file(s) selected")
        for f in resume_files:
            st.write(f"  - {f.name}")

# Analyze button
analyze_button = st.button("🔍 Analyze & Rank Resumes", type="primary", use_container_width=True)

if analyze_button:
    if not jd_input and not jd_file:
        st.error("Please provide a job description (paste text or upload file)")
    elif not resume_files:
        st.error("Please upload at least one resume file")
    else:
        # Load job description
        if jd_file:
            jd_text = jd_file.getvalue().decode('utf-8')
        else:
            jd_text = jd_input

        if len(jd_text.strip()) < 50:
            st.warning("Job description seems short. Results may be less accurate.")

        # Create temporary directory for resumes
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)

            # Save uploaded resumes to temp directory
            for uploaded_file in resume_files:
                file_path = temp_path / uploaded_file.name
                with open(file_path, 'wb') as f:
                    f.write(uploaded_file.getbuffer())

            # Initialize pipeline if not already done
            if st.session_state.pipeline is None:
                with st.spinner("Initializing AI models..."):
                    try:
                        st.session_state.pipeline = ResumeRankingPipeline(
                            spacy_model=spacy_model,
                            embedding_model=embedding_model
                        )
                    except Exception as e:
                        st.error(f"Error initializing pipeline: {str(e)}")
                        st.stop()

            # Run analysis
            with st.spinner("Analyzing resumes... This may take a few minutes."):
                try:
                    df = st.session_state.pipeline.run(
                        resumes_folder=str(temp_path),
                        job_description=jd_text,
                        output_path=None
                    )

                    # Clean up results for display
                    display_df = df.copy()
                    display_df['Matched Skills List'] = display_df['Matched Skills List'].str.wrap(50)

                    st.session_state.results_df = df

                except Exception as e:
                    st.error(f"Error during analysis: {str(e)}")
                    st.exception(e)

# Display results
if st.session_state.results_df is not None:
    st.divider()
    st.header("📊 Ranking Results")

    df = st.session_state.results_df

    # Summary stats
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Resumes", len(df))

    with col2:
        valid_resumes = df[df['Error'].isna()]
        st.metric("Successfully Parsed", len(valid_resumes))

    with col3:
        st.metric(
            "Top Score",
            f"{df['Final %'].max():.1f}%" if len(df) > 0 else "N/A"
        )

    with col4:
        st.metric(
            "Avg Score",
            f"{df['Final %'].mean():.1f}%" if len(df) > 0 else "N/A"
        )

    # Bar chart
    st.subheader("Score Comparison")

    chart_df = df[df['Error'].isna()][['Candidate Name', 'Semantic %', 'Skill %', 'Final %']].copy()
    chart_df = chart_df.sort_values('Final %', ascending=True).head(10)

    st.bar_chart(
        chart_df.set_index('Candidate Name')[['Semantic %', 'Skill %', 'Final %']],
        horizontal=True,
        color=["#3498db", "#f1c40f", "#e74c3c"]
    )

    # Results table
    st.subheader("Detailed Results")

    display_columns = [
        'Rank', 'Candidate Name', 'Filename', 'Semantic %', 'Skill %', 'Final %',
        'Matched Skills', 'Matched Skills List'
    ]

    display_df_full = df[display_columns].copy()

    st.dataframe(
        display_df_full,
        use_container_width=True,
        hide_index=True
    )

    # Expandable details for each resume
    st.subheader("Resume Details")

    for _, row in df.iterrows():
        if row['Error']:
            continue

        with st.expander(f"#{int(row['Rank'])} {row['Candidate Name']} - {row['Final %']}%"):
            col1, col2 = st.columns(2)

            with col1:
                st.write("**Scores:**")
                st.write(f"- Semantic: {row['Semantic %']}%")
                st.write(f"- Skills: {row['Skill %']}%")
                st.write(f"- Final: {row['Final %']}%")

            with col2:
                st.write("**Matched Skills:**")
                if row['Matched Skills List']:
                    skills_list = row['Matched Skills List'].split(', ')
                    for skill in skills_list[:15]:
                        st.write(f"- {skill}")
                    if len(skills_list) > 15:
                        st.write(f"... and {len(skills_list) - 15} more")

    # Download buttons
    st.divider()
    st.subheader("Export Results")

    col1, col2 = st.columns(2)

    with col1:
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Results as CSV",
            data=csv,
            file_name="resume_ranking_results.csv",
            mime="text/csv"
        )

    with col2:
        json_output = df.to_json(orient='records', indent=2)
        st.download_button(
            label="📥 Download Results as JSON",
            data=json_output,
            file_name="resume_ranking_results.json",
            mime="application/json"
        )

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Built with Sentence Transformers, spaCy, and Streamlit</p>
    <p>Scoring Formula: Final Score = 0.7 × Semantic Similarity + 0.3 × Skill Match</p>
</div>
""", unsafe_allow_html=True)
