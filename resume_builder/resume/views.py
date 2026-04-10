from django.db import transaction
from django.urls import reverse
from django.shortcuts import render,redirect,get_object_or_404
from django.template.loader import render_to_string
from .forms import *
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from playwright.sync_api import sync_playwright


def home(request):
   return render(request,'resume/home.html')


@login_required
def create_resume(request):
    select_template = request.GET.get("template","classic")

    temp_resume = Resume(user=request.user, template=select_template)
    
    if request.method == "POST":
        form = ResumeForm(request.POST, request.FILES)

        skill_fs = SkillFormSet(request.POST, instance=temp_resume, prefix="skills")
        edu_fs   = EducationFormSet(request.POST, instance=temp_resume, prefix="edu")
        exp_fs   = ExperienceFormSet(request.POST, instance=temp_resume, prefix="exp")
        lang_fs  = LanguageFormSet(request.POST, instance=temp_resume, prefix="lang")
        cert_fs  = CertificateFormSet(request.POST, instance=temp_resume, prefix="cert")

        if (form.is_valid() and skill_fs.is_valid() and edu_fs.is_valid()
                and exp_fs.is_valid() and lang_fs.is_valid() and cert_fs.is_valid()):

            with transaction.atomic():
                resume = form.save(commit=False)
                resume.user = request.user
                resume.template = select_template
                
                resume.save()

                skill_fs.instance = resume
                edu_fs.instance   = resume
                exp_fs.instance   = resume
                lang_fs.instance  = resume
                cert_fs.instance  = resume

                skill_fs.save()
                edu_fs.save()
                exp_fs.save()
                lang_fs.save()
                cert_fs.save()

            return redirect("resume:dashboard")

    else:
        form = ResumeForm()

        skill_fs = SkillFormSet(instance=temp_resume, prefix="skills")
        if  not skill_fs:
            skill_fs = SkillFormSet(instance=temp_resume, prefix="skills", initial=[{}])

        edu_fs = EducationFormSet(instance=temp_resume, prefix="edu")
        if not edu_fs.forms:
            edu_fs = EducationFormSet(instance=temp_resume,prefix="edu",initial=[{}])

        exp_fs = ExperienceFormSet(instance=temp_resume, prefix="exp")
        if not exp_fs.forms:
            exp_fs = ExperienceFormSet(instance=temp_resume, prefix="exp", initial=[{}])

        lang_fs  = LanguageFormSet(instance=temp_resume, prefix="lang")
        if not lang_fs.forms:
            lang_fs = LanguageFormSet(instance=temp_resume, prefix="lang", initial=[{}])
        cert_fs  = CertificateFormSet(instance=temp_resume, prefix="cert")
        if not cert_fs.forms:
            cert_fs = CertificateFormSet(instance=temp_resume, prefix="cert", initial=[{}])

    return render(request, "resume/create_resume.html", {
        "form": form,
        "skill_fs": skill_fs,
        "edu_fs": edu_fs,
        "exp_fs": exp_fs,
        "lang_fs": lang_fs,
        "cert_fs": cert_fs,
        "select_template": select_template,
    })

 

@login_required
def preview_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    skills = getattr(resume, "skills", None)
    skills_qs = skills.all() if skills is not None else resume.skill_set.all()

    educations = getattr(resume, "educations", None)
    educations_qs = educations.all() if educations is not None else resume.education_set.all()

    experiences = getattr(resume, "experiences", None)
    experiences_qs = experiences.all() if experiences is not None else resume.experience_set.all()

    languages = getattr(resume, "languages", None)
    languages_qs = languages.all() if languages is not None else resume.language_set.all()

    certificates = getattr(resume, "certificates", None)
    certificates_qs = certificates.all() if certificates is not None else resume.certificate_set.all()

    context = {
        "resume": resume,
        "skills": skills_qs,
        "educations": educations_qs,
        "experiences": experiences_qs,
        "languages": languages_qs,
        "certificates": certificates_qs,
    }

    return render(request, "resume/preview_resume.html", context)

@login_required
def dashboard(request):
    resume = Resume.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'resume/dashboard.html', {'resumes': resume})

@login_required
def choose_template(request):
    if request.method == 'POST':
        template = request.POST.get('template')
        return redirect(f"{reverse('resume:create')}?template={template}")
    return render(request, 'resume/choose_template.html')

@login_required
def resume_delete(request,resume_id):
    resume = get_object_or_404(Resume,id=resume_id,user=request.user)
    resume.delete()
    return redirect("resume:dashboard")

@login_required
def edit_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    if request.method == "POST":
        form = ResumeForm(request.POST, request.FILES, instance=resume)

        skill_fs = SkillFormSet(request.POST, instance=resume, prefix="skills")
        edu_fs   = EducationFormSet(request.POST, instance=resume, prefix="edu")
        exp_fs   = ExperienceFormSet(request.POST, instance=resume, prefix="exp")
        lang_fs  = LanguageFormSet(request.POST, instance=resume, prefix="lang")
        cert_fs  = CertificateFormSet(request.POST, instance=resume, prefix="cert")

        if (form.is_valid() and skill_fs.is_valid() and edu_fs.is_valid()
                and exp_fs.is_valid() and lang_fs.is_valid() and cert_fs.is_valid()):
            with transaction.atomic():
                form.save()
                skill_fs.save()
                edu_fs.save()
                exp_fs.save()
                lang_fs.save()
                cert_fs.save()

            return redirect("resume:dashboard")

    else:
        form = ResumeForm(instance=resume)

        skill_fs = SkillFormSet(instance=resume, prefix="skills")
        edu_fs   = EducationFormSet(instance=resume, prefix="edu")
        exp_fs   = ExperienceFormSet(instance=resume, prefix="exp")
        lang_fs  = LanguageFormSet(instance=resume, prefix="lang")
        cert_fs  = CertificateFormSet(instance=resume, prefix="cert")

    return render(request, "resume/create_resume.html", {
        "form": form,
        "skill_fs": skill_fs,
        "edu_fs": edu_fs,
        "exp_fs": exp_fs,
        "lang_fs": lang_fs,
        "cert_fs": cert_fs,
        "is_edit": True,
        "resume_id": resume.id,
    })

@login_required
def download_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    print_url = request.build_absolute_uri(
        reverse("resume:preview_print", args=[resume.id])
    )

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()

        cookies = []
        host = request.get_host().split(":")[0]
        for k, v in request.COOKIES.items():
            cookies.append({
                "name": k,
                "value": v,
                "domain": host,
                "path": "/",
            })
        if cookies:
            context.add_cookies(cookies)

        page = context.new_page()
        page.goto(print_url, wait_until="networkidle")

        page.emulate_media(media="print")

        pdf_bytes = page.pdf(
            format="A4",
            landscape=True,
            print_background=True,
            margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
            display_header_footer=False,
            prefer_css_page_size=True,
            page_ranges="1",
            scale=1,
        )

        context.close()
        browser.close()

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{resume.full_name}_cv.pdf"'
    return response
    

@login_required
def preview_resume_print(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)

    context = {
        "resume": resume,
        "skills": resume.skills.all(),
        "educations": resume.educations.all(),
        "experiences": resume.experiences.all(),
        "languages": resume.languages.all(),
        "certificates": resume.certificates.all(),
        "print_mode": True,
    }
    return render(request, "resume/preview_resume_print.html", context)