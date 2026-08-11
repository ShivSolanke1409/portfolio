from django.contrib import messages
from django.shortcuts import render

from .models import (
    Certification,
    ContactMessage,
    Education,
    Experience,
    Profile,
    Project,
    Skill,
)


def home(request):
    profile = Profile.objects.order_by("id").first()
    if not profile:
        profile = Profile.objects.create(
            name="Shiv Solanke",
            tagline="Python Django Backend Developer",
            bio="I design secure, scalable backend systems and clean digital experiences.",
            github_url="https://github.com/shiv-solanke",
            linkedin_url="https://www.linkedin.com/",
            email="hello@shiv.dev",
            location="Pune, India",
        )

    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name", "").strip(),
            email=request.POST.get("email", "").strip(),
            subject=request.POST.get("subject", "").strip(),
            message=request.POST.get("message", "").strip(),
        )
        messages.success(request, "Your message has been received. I will get back to you shortly.")

    context = {
        "profile": profile,
        "featured_projects": Project.objects.filter(featured=True).order_by("order", "-id")[:3],
        "projects": Project.objects.all().order_by("order", "-id"),
        "skills": Skill.objects.all().order_by("category", "order", "name"),
        "experiences": Experience.objects.all().order_by("order", "-start_date"),
        "education": Education.objects.all().order_by("-year"),
        "certifications": Certification.objects.all().order_by("-issue_date"),
    }
    return render(request, "home.html", context)