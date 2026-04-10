from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from resume.models import Resume

from .services.adzuna_client import search_adzuna
from .services.remotive import search_remotive
from .services.ml_matching import score_match_percent

def build_resume_text(resume: Resume) -> str:
    skills = [s.name for s in resume.skills.all()]
    
    educ = [
        f"{e.school_name} {e.degree or ''} {e.start_year or ''} {e.end_year or ''}".strip()
        for e in resume.educations.all()
    ]
    
    exp = [
        f"{x.role} {x.company or ''} {x.description or ''}".strip()
        for x in resume.experiences.all()
    ]

    parts = [
        resume.full_name,
        resume.summary or "",
        "Skills: " + ", ".join(skills),
        "Education: " + " | ".join(educ),
        "Experience: " + " | ".join(exp),
    ]
    return "\n".join([p for p in parts if p])

def build_query_from_resume(resume: Resume) -> str:
    skills = [s.name for s in resume.skills.all()][:6]
    role = resume.experiences.first().role if resume.experiences.exists() else ""
    q = " ".join([role] + skills).strip()
    return q or "software developer"

def dedupe_key(title: str, company: str, url: str) -> str:
    if url:
        return url.strip().lower()
    return (title.strip().lower() + "|" + company.strip().lower())

@login_required
def find_jobs(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    query = build_query_from_resume(resume)
    resume_text = build_resume_text(resume)

    results = []
    seen = set()

    adz_jobs = search_adzuna(query=query, country="gb", results_per_page=12, page=1)
    for j in adz_jobs:
        title = j.get("title", "") or ""
        company = (j.get("company") or {}).get("display_name", "") or ""
        location = (j.get("location") or {}).get("display_name", "") or ""
        url = j.get("redirect_url") or ""
        desc = (j.get("description") or "")[:5000]

        key = dedupe_key(title, company, url)
        if key in seen:
            continue
        seen.add(key)

        job_text = f"{title}\n{company}\n{location}\n{desc}"
        match = score_match_percent(resume_text, job_text)

        results.append({
            "source": "adzuna",
            "title": title,
            "company": company,
            "location": location,
            "url": url,
            "match": match,
        })

    rem_jobs = search_remotive(query)
    for j in rem_jobs:
        title = j.get("title", "") or ""
        company = j.get("company_name", "") or ""
        location = j.get("candidate_required_location", "") or "Remote"
        url = j.get("url", "") or ""
        desc = (j.get("description") or "")[:5000]

        key = dedupe_key(title, company, url)
        if key in seen:
            continue
        seen.add(key)

        job_text = f"{title}\n{company}\n{location}\n{desc}"
        match = score_match_percent(resume_text, job_text)

        results.append({
            "source": "remotive",
            "title": title,
            "company": company,
            "location": location,
            "url": url,
            "match": match,
        })

    results.sort(key=lambda x: x["match"], reverse=True)

    return render(request, "job_matcher/results.html", {
        "resume": resume,
        "query": query,
        "results": results,
    })