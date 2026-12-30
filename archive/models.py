from django.db import models

# Create your models here.
from django.db import models

TABLE = str.maketrans("يك۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "یک" + "0123456789" * 2)


def normalize(text):
    return text.translate(TABLE).strip()
class Document(models.Model):
    name = models.CharField("نام مشتری", max_length=100)
    national_id = models.CharField("کد ملی", max_length=20)
    title = models.CharField("عنوان مدرک", max_length=100)
    file = models.FileField("فایل", upload_to="%Y/%m")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.name}"

    
    def save(self, *args, **kwargs):
        self.name = normalize(self.name)
        self.national_id = normalize(self.national_id)
        super().save(*args, **kwargs)