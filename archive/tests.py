import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings

from .models import Document


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class ArchiveTest(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user("test"))

    def upload(self, filename="scan.pdf"):
        return self.client.post("/", {
            "name": "علي نمونه",
            "national_id": "۰۰۱۲",
            "title": "کارت",
            "location": "قفسه 2",
            "file": SimpleUploadedFile(filename, b"test"),
        })

    def test_upload(self):
        self.upload()
        self.assertEqual(Document.objects.count(), 1)

    def test_wrong_file_type(self):
        self.upload("virus.exe")
        self.assertEqual(Document.objects.count(), 0)

    def test_search(self):
        self.upload()
        self.assertContains(self.client.get("/", {"q": "علی"}), "قفسه 2")
        self.assertContains(self.client.get("/", {"q": "0012"}), "قفسه 2")
        self.assertNotContains(self.client.get("/", {"q": "رضا"}), "قفسه 2")

    def test_login_is_required(self):
        self.upload()
        url = Document.objects.get().file.url
        self.client.logout()
        self.assertEqual(self.client.get("/").status_code, 302)
        self.assertEqual(self.client.get(url).status_code, 302)

    def test_delete(self):
        self.upload()
        document = Document.objects.get()
        url = f"/delete/{document.pk}/"
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.assertEqual(Document.objects.count(), 0)
        self.assertFalse(document.file.storage.exists(document.file.name))
