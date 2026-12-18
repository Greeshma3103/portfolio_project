from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Certification, Education, PortfolioProfile, Project, Resume, Skill


def portfolio_context(contact_form=None):
    return {
        "profile": PortfolioProfile.objects.first(),
        "education_list": Education.objects.all(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(is_published=True),
        "certifications": Certification.objects.all(),
        "resume": Resume.objects.first(),
        "contact_form": contact_form or ContactForm(),
    }


def home(request):
    return render(request, "main/index.html", portfolio_context())


def about(request):
    return render(request, "main/about.html", portfolio_context())


def projects(request):
    return render(request, "main/projects.html", portfolio_context())


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_published=True)
    return render(
        request,
        "main/project_detail.html",
        {**portfolio_context(), "project": project},
    )


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your note is on its way. Thanks for reaching out!")
            return redirect("home")
    else:
        form = ContactForm()
    return render(request, "main/contact.html", portfolio_context(form))
