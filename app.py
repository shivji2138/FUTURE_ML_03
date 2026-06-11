import streamlit as st
import pandas as pd

from src.resume_parser import text_extraction
from src.ranking import ranking
from src.skill_extractor import extract_skills
from src.text_cleaning import clean_text

st.set_page_config(page_title="Resume Screening System", layout='wide')

st.title("Resume Screening System")

st.write("Upload resumes and job description to rank resumes")

uploaded_jd = st.file_uploader("Upload Job Description (.txt)",type=['txt'])

uploaded_resumes = st.file_uploader("Upload Resumes (.PDF)",type=['pdf'],accept_multiple_files=True)

if st.button('Analyse Candidates'):
    if uploaded_jd and uploaded_resumes:
        jd_text = uploaded_jd.read().decode('utf-8')
        cleaned_jd = clean_text(jd_text)

        resume_texts = []
        resume_names =[]

        for resume in uploaded_resumes:
            text = text_extraction(resume)
            cleaned = clean_text(text)
            resume_texts.append(cleaned)
            resume_names.append(resume.name)
        
        scores = ranking(cleaned_jd, resume_texts)
        required_skills = extract_skills(jd_text)
        results =[]

        for i in range(len(resume_names)):
            candidates_skills = extract_skills(resume_texts[i])

            missing = list(set(required_skills)-set(candidates_skills))

            results.append({
                "Resume":resume_names[i],
                "Match Score(%)": round(scores[i]*100, 2),
                "Skills Found":", ".join(candidates_skills),
                "Missing Skills":", ".join(missing)
            })

            df = pd.DataFrame(results)

            df=df.sort_values(by="Match Score(%)",ascending=False)

            st.success("Analysis Completed")

            st.dataframe(df)

            csv = df.to_csv(index=False)

            st.download_button("Download REsults", csv,"ranked_candidates.csv","texts/csv")
        
    else:
        st.warning("Please upload Job Description and Resumes")
