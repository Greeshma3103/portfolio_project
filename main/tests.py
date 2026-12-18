from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, PortfolioProfile, Project, Skill


class PortfolioPageTests(TestCase):
    def test_homepage_renders_database_content_without_claiming_skill_percentages(self):
        PortfolioProfile.objects.create(
            name="Greeshma",
            role="Python developer",
            introduction="I build useful things.",
            about="I enjoy thoughtful software.",
        )
        Project.objects.create(
            title="Expense Tracker",
            slug="expense-tracker",
            description="A simple way to track spending.",
            technologies="Django, SQLite",
        )
        Skill.objects.create(name="Python")

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Expense Tracker")
        self.assertContains(response, "Python")
        self.assertNotContains(response, 'role="progressbar"')

    def test_contact_form_persists_valid_message(self):
        response = self.client.post(
            reverse("contact"),
            {
                "full_name": "  Ada   Lovelace  ",
                "email": "ada@example.com",
                "subject": "A collaboration",
                "message": "  I would love to connect.  ",
            },
        )

        self.assertRedirects(response, reverse("home"))
        message = ContactMessage.objects.get()
        self.assertEqual(message.full_name, "Ada Lovelace")
        self.assertEqual(message.message, "I would love to connect.")

    def test_contact_form_rejects_invalid_email_without_saving(self):
        response = self.client.post(
            reverse("contact"),
            {
                "full_name": "Ada Lovelace",
                "email": "not-an-email",
                "subject": "A collaboration",
                "message": "Hello",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["contact_form"].errors)
        self.assertEqual(ContactMessage.objects.count(), 0)
