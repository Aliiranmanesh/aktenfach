from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DocumentForm
from .models import Document, normalize


@login_required
def home(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = DocumentForm()

    query = normalize(request.GET.get("q", ""))
    documents = Document.objects.filter(
        Q(name__icontains=query) | Q(national_id__icontains=query)
    ).order_by("-uploaded_at")
    return render(request, "home.html", {"form": form, "documents": documents, "query": query})


@login_required
def open_file(request, name):
    document = get_object_or_404(Document, file=name)
    return FileResponse(document.file.open("rb"))
