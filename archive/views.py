from django.shortcuts import redirect, render

from .forms import DocumentForm
from .models import Document


def home(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = DocumentForm()

    documents = Document.objects.order_by("-uploaded_at")
    return render(request, "home.html", {"form": form, "documents": documents})