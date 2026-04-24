from django.urls import re_path

from . import views

# django.conf.urls.url() was removed in Django 4.2.
# Using re_path() as a direct replacement for regex patterns.
# Note: We keep regex patterns for now; could be converted to path() with converters later.
urlpatterns = [
    re_path(r"^$", views.index, name="index"),
    re_path(r"^add/$", views.add_task, name="add_task"),
    re_path(r"^edit/(?P<task_id>\d+)/$", views.edit_task, name="edit_task"),
    re_path(r"^toggle/(?P<task_id>\d+)/$", views.toggle_task, name="toggle_task"),
    re_path(r"^delete/(?P<task_id>\d+)/$", views.delete_task, name="delete_task"),
    re_path(r"^stats/$", views.stats, name="stats"),
    re_path(r"^inspiration/$", views.inspiration, name="inspiration"),
    re_path(r"^api/tasks/$", views.api_tasks, name="api_tasks"),
    re_path(r"^api/tasks/(?P<task_id>\d+)/$", views.api_task_detail, name="api_task_detail"),
    re_path(r"^api/analytics/$", views.api_analytics, name="api_analytics"),
    re_path(r"^api/import/$", views.api_import_tasks, name="api_import_tasks"),
    re_path(r"^api/sync-dashboard/$", views.api_sync_dashboard, name="api_sync_dashboard"),
]
