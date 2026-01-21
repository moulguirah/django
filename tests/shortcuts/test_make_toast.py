from django.shortcuts import make_toast
from django.test import SimpleTestCase

class MakeToastTests(SimpleTestCase):
    def test_make_toast_success(self):
        self.assertIn(make_toast(), "Toast")
    