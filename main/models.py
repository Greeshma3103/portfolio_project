from django.core.validators import FileExtensionValidator, MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


class PortfolioProfile(models.Model):
    name = models.CharField(max_length=100, default="Greeshma")
    role = models.CharField(
        max_length=180,
        default="Python & Django Developer | Computer Science Student",
    )
    introduction = models.TextField()
    about = models.TextField()
    objective = models.TextField(blank=True)
    interests = models.TextField(blank=True, help_text="Separate interests with commas.")
    problem_solving = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    profile_image = models.ImageField(upload_to="profile/", blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "portfolio profile"
        verbose_name_plural = "portfolio profile"

    def __str__(self):
        return self.name

    @property
    def interest_list(self):
        return [interest.strip() for interest in self.interests.split(",") if interest.strip()]


class Project(models.Model):
    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    technologies = models.CharField(
        max_length=240,
        help_text="Comma-separated technologies, for example: Django, SQLite, JavaScript",
    )
    image = models.ImageField(upload_to="projects/", blank=True)
    github_url = models.URLField(blank=True)
    live_demo_url = models.URLField(blank=True)
    is_published = models.BooleanField(default=True)
    display_order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title

    @property
    def technology_list(self):
        return [technology.strip() for technology in self.technologies.split(",") if technology.strip()]

    def get_absolute_url(self):
        return reverse("project_detail", kwargs={"slug": self.slug})


class Skill(models.Model):
    name = models.CharField(max_length=80)
    icon_label = models.CharField(max_length=4, blank=True)
    proficiency = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Optional percentage from 0 to 100. Leave blank to hide the proficiency bar.",
    )
    display_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class Education(models.Model):
    degree = models.CharField(max_length=180)
    institution = models.CharField(max_length=180)
    start_year = models.CharField(max_length=20)
    end_year = models.CharField(max_length=30, blank=True, help_text="Use Present for a current course.")
    grade = models.CharField(max_length=40, blank=True)
    details = models.TextField(blank=True)
    display_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-start_year"]

    def __str__(self):
        return f"{self.degree} — {self.institution}"

    @property
    def year_range(self):
        return f"{self.start_year} – {self.end_year}" if self.end_year else self.start_year


class Certification(models.Model):
    title = models.CharField(max_length=180)
    organization = models.CharField(max_length=140, blank=True)
    completed_on = models.DateField(null=True, blank=True)
    certificate_file = models.FileField(
        upload_to="certificates/",
        blank=True,
        validators=[FileExtensionValidator(["pdf", "png", "jpg", "jpeg", "webp"])],
    )
    display_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title


class Resume(models.Model):
    title = models.CharField(max_length=120, default="Greeshma — Resume")
    pdf = models.FileField(
        upload_to="resume/",
        validators=[FileExtensionValidator(["pdf"])],
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = "resume"

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField(max_length=5000)
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.subject} — {self.full_name}"
