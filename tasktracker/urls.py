from django.urls import re_path, include
from django.contrib import admin

# django.conf.urls.url() was removed in Django 4.2.
# Using re_path() as a direct replacement for regex patterns.
urlpatterns = [
    re_path(r"^admin/", admin.site.urls),
    re_path(r"^", include("tasks.urls")),
]
