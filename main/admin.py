from django.contrib import admin

from .models import Certification, ContactMessage, Education, PortfolioProfile, Project, Resume, Skill


@admin.register(PortfolioProfile)
class PortfolioProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Introduction", {"fields": ("name", "role", "introduction", "profile_image")}),
        ("About", {"fields": ("about", "objective", "interests", "problem_solving")}),
        ("Contact & social", {"fields": ("email", "github_url", "linkedin_url")}),
    )

    def has_add_permission(self, request):
        return not PortfolioProfile.objects.exists()


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "display_order")
    list_editable = ("is_published", "display_order")
    list_filter = ("is_published",)
    search_fields = ("title", "description", "technologies")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "proficiency", "display_order")
    list_editable = ("proficiency", "display_order")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("degree", "institution", "year_range", "grade", "display_order")
    list_editable = ("display_order",)


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "completed_on", "display_order")
    list_editable = ("display_order",)
    search_fields = ("title", "organization")


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("title", "updated_at")
    readonly_fields = ("updated_at",)

    def has_add_permission(self, request):
        return not Resume.objects.exists()


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "full_name", "email", "submitted_at", "is_read")
    list_filter = ("is_read", "submitted_at")
    list_editable = ("is_read",)
    search_fields = ("full_name", "email", "subject", "message")
    readonly_fields = ("full_name", "email", "subject", "message", "submitted_at")

    def has_add_permission(self, request):
        return False
