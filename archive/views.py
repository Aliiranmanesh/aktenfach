from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

from .models import Document


def home(request):
    documents = Document.objects.order_by("-uploaded_at")
    return render(request, "home.html", {"documents": documents})