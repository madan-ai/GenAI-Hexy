
import streamlit as st
import requests
import pandas as pd

st.title("AI-Powered Resume Screener (Demo UI)")
st.write("Backend: FastAPI. Start with: `uvicorn app.main:app --reload`")

with st.form("rank"):
    title = st.text_input("Job Title", "Senior Data Engineer")
    desc = st.text_area("Job Description", "Looking for Python, SQL, Airflow, Azure Data Factory, 5+ years...")
    uploads = st.file_uploader("Upload Resumes (.pdf/.docx/.txt)", type=["pdf","docx","txt"], accept_multiple_files=True)
    submit = st.form_submit_button("Rank Candidates")

if submit and uploads:
    files = [("files", (u.name, u.getvalue())) for u in uploads]
    data = {"job_title": title, "job_description": desc}
    try:
        res = requests.post("http://localhost:8000/rank", data=data, files=files, timeout=120)
        if res.status_code == 200:
            js = res.json()
            rows = []
            for r in js["results"]:
                rows.append({
                    "filename": r["filename"],
                    "score": r["score"],
                    "years_experience": r["meta"]["years_experience"],
                    "skills": ", ".join(r["meta"]["skills"]),
                })
            st.dataframe(pd.DataFrame(rows).sort_values("score", ascending=False))
        else:
            st.error(res.text)
    except Exception as e:
        st.error(str(e))
