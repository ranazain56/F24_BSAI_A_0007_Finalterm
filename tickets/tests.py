
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Category, Ticket


class TicketModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="student1",
            password="testpassword123"
        )

        self.category = Category.objects.create(
            name="Network"
        )

        self.ticket = Ticket.objects.create(
            title="Wi-Fi connection problem",
            description="The internet is not working.",
            priority="High",
            category=self.category,
            reporter=self.user
        )

    def test_ticket_creation(self):
        self.assertEqual(self.ticket.title, "Wi-Fi connection problem")
        self.assertEqual(self.ticket.priority, "High")
        self.assertEqual(self.ticket.reporter, self.user)

    def test_ticket_string_representation(self):
        self.assertEqual(str(self.ticket), "Wi-Fi connection problem")

    def test_ticket_get_absolute_url(self):
        self.assertEqual(
            self.ticket.get_absolute_url(),
            reverse("ticket_detail", kwargs={"pk": self.ticket.pk})
        )

    def test_category_protects_existing_tickets(self):
        from django.db.models import ProtectedError

        with self.assertRaises(ProtectedError):
            self.category.delete()
