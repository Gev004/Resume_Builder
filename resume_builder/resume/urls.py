from django.urls import path
from .views import *

app_name = "resume"

urlpatterns = [
   path("", home, name="home"),
   path('create/', create_resume, name='create'),
   path('preview/<int:resume_id>/', preview_resume, name='preview'),
   path('dashboard/', dashboard, name='dashboard'),
   path('delete/<int:resume_id>/', resume_delete, name='delete'),
   path("edit/<int:resume_id>/", edit_resume, name="edit"),
   path('choose-template/', choose_template, name='choose_template'),
   path("preview/<int:resume_id>/print/", preview_resume_print, name="preview_print"),
   path("download/<int:resume_id>/", download_resume, name="download"),
   path("print/<int:resume_id>/", preview_resume_print, name="print"),
]