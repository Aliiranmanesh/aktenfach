from django.contrib import admin

from .models import Document


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ["title", "name", "national_id", "location"]
    search_fields = ["name", "national_id"]
