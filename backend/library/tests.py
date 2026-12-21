import json
from django.test import TestCase
from .models import Book, Member, Loan


class BorrowBookTest(TestCase):

    def test_cannot_borrow_unavailable_book(self):
        member = Member.objects.create(
            name="Test Member",
            email="test@example.com"
        )

        book = Book.objects.create(
            title="Fourth Wing",
            author="Rebecca Yarros",
            available=False
        )

        response = self.client.post(
            "/api/borrow/",
            data=json.dumps({
                "member_id": member.id,
                "book_id": book.id
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"],
            "This book is already on loan"
        )
        self.assertEqual(Loan.objects.count(), 0)