from django.contrib import admin
from django.urls import path
from students.views import registration

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", registration, name="registration"),
]
