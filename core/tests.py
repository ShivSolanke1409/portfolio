from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Profile


class HomePageTests(TestCase):
    def test_home_page_renders_successfully(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About")
        self.assertContains(response, "Projects")

    def test_home_page_uses_profile_context(self):
        profile = Profile.objects.create(
            name="Shiv Solanke",
            tagline="Backend Engineer",
            bio="I build robust Django systems.",
        )

        response = self.client.get(reverse("home"))

        self.assertEqual(response.context["profile"], profile)

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "Alex Morgan",
                "email": "alex@example.com",
                "subject": "Project Inquiry",
                "message": "I would like to discuss a collaboration.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(ContactMessage.objects.filter(email="alex@example.com").exists())
