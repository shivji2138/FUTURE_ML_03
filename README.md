# 📄 AI Resume Screening & Candidate Ranking System

An AI-powered Resume Screening System that automatically analyzes resumes, matches them against a job description, ranks candidates based on their suitability, and identifies missing skills.

Built using **Python**, **Natural Language Processing (NLP)**, **Scikit-learn**, and **Streamlit**.

---

## 🚀 Features

* Resume text extraction from PDF files
* Text preprocessing and cleaning
* Skill extraction from resumes and job descriptions
* Candidate ranking based on job-role fit
* Skill gap identification
* Interactive Streamlit dashboard
* Downloadable candidate ranking report

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Scikit-learn
* Pandas
* NLTK
* PyPDF2
* TF-IDF Vectorization
* Cosine Similarity

---

## 📂 Project Structure

```plaintext
resume-screening-app/
│
├── app.py
├── requirements.txt
│
├── src/
│   ├── parser.py
│   ├── cleaner.py
│   ├── skills.py
│   └── ranking.py
│
└── output/
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/resume-screening-app.git
cd resume-screening-app
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download NLTK Data

```python
import nltk
nltk.download('stopwords')
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 📋 How It Works

### Step 1: Upload Job Description

Upload a text file containing the job requirements and desired skills.

### Step 2: Upload Resumes

Upload multiple candidate resumes in PDF format.

### Step 3: Analysis

The system:

* Extracts text from resumes
* Cleans and preprocesses text
* Extracts relevant skills
* Computes similarity scores
* Identifies missing skills

### Step 4: Results

Candidates are ranked according to their compatibility with the job description.

---

## 🧠 Machine Learning Workflow

```plaintext
Resume PDFs
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
Skill Extraction
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Candidate Ranking
      ↓
Skill Gap Analysis
```

---

## 📊 Output Example

| Resume       | Match Score (%) | Skills Found       | Missing Skills |
| ------------ | --------------- | ------------------ | -------------- |
| Resume_1.pdf | 89.20           | Python, SQL, Flask | NLP            |
| Resume_2.pdf | 75.40           | Python, Git        | SQL, Flask     |

---

## 🎯 Use Cases

* HR Recruitment
* Resume Screening
* Talent Acquisition
* Applicant Tracking Systems (ATS)
* Hiring Automation

---

## 🔮 Future Enhancements

* BERT-based semantic matching
* Resume ATS score analysis
* Skill recommendation engine
* Interview question generation
* Candidate dashboard
* Recruiter authentication
* Database integration
* Email notifications

---

## 📸 Screenshots


<img width="1919" height="1134" alt="Screenshot 2026-06-11 123915" src="https://github.com/user-attachments/assets/5a0fce43-cb79-4a3d-bd2f-3a4d0250dcbc" />
<img width="1913" height="1103" alt="Screenshot 2026-06-11 123948" src="https://github.com/user-attachments/assets/fdce19e9-85da-4d2b-81c8-9ca9ff68602c" />
<img width="1908" height="1147" alt="Screenshot 2026-06-11 124137" src="https://github.com/user-attachments/assets/df2b6914-8731-4a40-8a2e-33bd08e6315e" />



```plaintext
screenshots/
├── home_page.png
├── ranking_results.png
└── analytics_dashboard.png
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

Feel free to fork the repository and submit pull requests.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Shiva Akash R

B.Tech Information Technology Student

Passionate about Software Development, AI/ML, and Building Real-World Solutions.

If you found this project useful, consider giving it a ⭐ on GitHub.
