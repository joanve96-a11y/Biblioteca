from django.contrib import admin
from django.urls import path, include   # 👈 usamos include

urlpatterns = [
    path("admin/", admin.site.urls),
]
