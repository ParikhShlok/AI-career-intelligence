from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from .serializers import ResumeSerializer


class ResumeSerializerTests(TestCase):
    def test_accepts_file_alias_for_resume_upload(self):
        payload = {
            "title": "Test Resume",
            "file": SimpleUploadedFile(
                "resume.pdf",
                b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n",
                content_type="application/pdf",
            ),
        }

        serializer = ResumeSerializer(data=payload)

        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertIn("resume_file", serializer.validated_data)
