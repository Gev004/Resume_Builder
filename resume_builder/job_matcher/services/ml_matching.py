import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def clean_text(t: str) -> str:
    t = (t or "").lower()
    t = re.sub(r"[^a-z0-9\s+#.-]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def score_match_percent(resume_text: str, job_text: str) -> int:
    resume_text = clean_text(resume_text)
    job_text = clean_text(job_text)

    if not resume_text or not job_text:
        return 0

    vec = TfidfVectorizer(
    stop_words=None,
    ngram_range=(1, 2),   
    max_features=5000
                        )
    X = vec.fit_transform([resume_text, job_text])
    sim = cosine_similarity(X[0:1], X[1:2])[0][0]  # 0..1
    return int(sim * 100)

def make_query(query: str) -> str:
    clean = re.sub(r'[\/&@$]', '', query)
    return ",".join(clean.split())