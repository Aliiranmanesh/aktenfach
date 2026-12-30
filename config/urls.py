from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from archive import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("files/<path:name>", views.open_file, name="open_file"),
    path("delete/<int:pk>/", views.delete_document, name="delete_document"),
    path("admin/", admin.site.urls),
]
