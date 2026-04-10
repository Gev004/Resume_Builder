from .ml_matching import make_query
import requests
from django.conf import settings

def search_adzuna(query, country="us", results_per_page=10, page=1):
    app_id = getattr(settings, "ADZUNA_APP_ID", "")
    app_key = getattr(settings, "ADZUNA_APP_KEY", "")
    
    querys = make_query(query)
    
    if not app_id or not app_key:
        raise RuntimeError("Adzuna API credentials are not set in settings.")
    
    url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/{page}"
    params = {
        "app_id": app_id,
        "app_key": app_key,
        "what": querys,
        "results_per_page": results_per_page,
        "content-type": "application/json"
    }
    

    
    r = requests.get(url, params=params)
    r.raise_for_status()
    return r.json().get("results", [])
    

