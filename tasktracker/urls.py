from django.urls import re_path, include
from django.contrib import admin

# django.conf.urls.url() was deprecated in Django 4.0 and REMOVED in 4.2.
# A major upgrade to Django 5.x must switch these routes to path()/re_path().
urlpatterns = [
    re_path(r"^admin/", admin.site.urls),
    re_path(r"^", include("tasks.urls")),
]
