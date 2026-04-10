from django.urls import path
from .views import *

app_name = "job_matcher"

urlpatterns = [
    path("find/<int:resume_id>/", find_jobs, name="find_jobs"),
]
