from django.db import models
from django.contrib.auth.models import User

class Resume(models.Model):
   
   TEMPLATE_CHOICES = [
        ('classic', 'Classic Template'),
        ('modern', 'Modern Template'),
        ('minimal', 'Minimal Template'),
    ]
   
   user = models.ForeignKey(User, on_delete=models.CASCADE)
   template = models.CharField(max_length=20, choices=TEMPLATE_CHOICES, default='classic')
   full_name = models.CharField(max_length=100)
   email = models.EmailField()
   phone = models.CharField()
   summary = models.TextField(blank=True)
   linkedin = models.URLField(blank=True)
   github = models.URLField(blank=True)
   photo = models.ImageField(upload_to="resume_photos/", blank=True, null=True)
   show_summary = models.BooleanField(default=True)
   show_skills = models.BooleanField(default=True)
   show_education = models.BooleanField(default=True)
   show_experience = models.BooleanField(default=True)
   show_certificates = models.BooleanField(default=True)
   created_at = models.DateTimeField(auto_now_add=True)
   
   def __str__(self):
      return f"{self.full_name}'s resume"
   
   
class Skill(models.Model):
   resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='skills')
   name = models.CharField(max_length=100)
      
   def __str__(self):
      return f"{self.name} ({self.resume.full_name})"
   
class Education(models.Model):
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='educations')
    school_name = models.CharField(max_length=150)
    degree = models.CharField(max_length=150, blank=True)
    start_year = models.IntegerField(null=True, blank=True)
    end_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.school_name} ({self.resume.full_name})"
     
     
class Experience(models.Model):
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=150)
    role = models.CharField(max_length=150)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.role} @ {self.company}"

class Language(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="languages")
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.name} ({self.level})" if self.level else self.name


class Certificate(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="certificates")
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200, blank=True)
    date = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.title