from django.shortcuts import render
from bio.models import Bio
from education.models import Education
from skills.models import Skill
from experience.models import Experience

def home_view(request):
    context = {
        'bio': Bio.objects.first(),
        'education_list': Education.objects.all(),
        'skills_list': Skill.objects.all(),
        'projects_list': Experience.objects.filter(is_project=True),
        'experience_list': Experience.objects.filter(is_project=False),
    }
    return render(request, 'index.html', context)