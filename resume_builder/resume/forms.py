import re

from django import forms
from django.forms import inlineformset_factory, BaseInlineFormSet
from .models import Resume, Skill, Education, Experience, Language, Certificate


class BaseOptionalInlineFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()

        for form in self.forms:
            if not form.cleaned_data:
                continue

            if self.can_delete and form.cleaned_data.get('DELETE'):
                continue

            if not any(
                form.cleaned_data.get(field)
                for field in form.cleaned_data
                if field != "DELETE"
            ):
                form.cleaned_data.clear()


class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = [
            'full_name', 'email', 'phone',
            'linkedin', 'github', 'photo', 'summary',
            'show_summary', 'show_skills',
            'show_education', 'show_experience',
            'show_certificates'
        ]



class SkillForm(forms.ModelForm):
    name = forms.CharField(required=False)

    class Meta:
        model = Skill
        fields = ['name']


class EducationForm(forms.ModelForm):
    year = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "placeholder": "2022-2026",
        })
    )

    class Meta:
        model = Education
        fields = ["school_name", "degree", "start_year", "end_year"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            if self.instance.start_year and self.instance.end_year:
                self.fields["year"].initial = f"{self.instance.start_year}-{self.instance.end_year}"

    def clean(self):
        cleaned = super().clean()
        year = cleaned.get("year")

        if year:
            year = year.strip()

            if not re.match(r"^\d{4}-\d{4}$", year):
                self.add_error("year", "Use format: 2022-2026")
                return cleaned

            start, end = year.split("-")
            start = int(start)
            end = int(end)

            if start > end:
                self.add_error("year", "Start year must be before end year")
                return cleaned

            cleaned["start_year"] = start
            cleaned["end_year"] = end

        return cleaned

class ExperienceForm(forms.ModelForm):
    company = forms.CharField(required=False)
    role = forms.CharField(required=False)
    description = forms.CharField(required=False)
    start_date = forms.DateField(
        required=False,
        input_formats=['%Y-%m']
    )
    end_date = forms.DateField(
        required=False,
        input_formats=['%Y-%m']
    )

    class Meta:
        model = Experience
        fields = ['company', 'role', 'start_date', 'end_date', 'description']


class LanguageForm(forms.ModelForm):
    name = forms.CharField(required=False)

    class Meta:
        model = Language
        fields = ['name', 'level']


class CertificateForm(forms.ModelForm):
    title = forms.CharField(required=False)
    issuer = forms.CharField(required=False)
    date = forms.CharField(required=False)

    class Meta:
        model = Certificate
        fields = ['title', 'issuer', 'date']
        
    def clean_date(self):
        date = self.cleaned_data.get("date")

        if date:
            import re

            if not re.match(r"^\d{4}$", date):
                raise forms.ValidationError("Enter year like 2010")

        return date



SkillFormSet = inlineformset_factory(
    Resume, Skill,
    form=SkillForm,
    formset=BaseOptionalInlineFormSet,
    extra=0,
    can_delete=True
)

EducationFormSet = inlineformset_factory(
    Resume, Education,
    form=EducationForm,
    formset=BaseOptionalInlineFormSet,
    extra=0,
    can_delete=True
)

ExperienceFormSet = inlineformset_factory(
    Resume, Experience,
    form=ExperienceForm,
    formset=BaseOptionalInlineFormSet,
    extra=0,
    can_delete=True
)

LanguageFormSet = inlineformset_factory(
    Resume, Language,
    form=LanguageForm,
    formset=BaseOptionalInlineFormSet,
    extra=0,
    can_delete=True
)

CertificateFormSet = inlineformset_factory(
    Resume, Certificate,
    form=CertificateForm,
    formset=BaseOptionalInlineFormSet,
    extra=0,
    can_delete=True
)