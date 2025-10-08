from django.contrib import admin
from django.urls import path
from fapp import views

urlpatterns = [
    path("admin/", admin.site.urls),

    # CRUD
    path("", views.person_list_create, name="person_list"),          # Read + Create
    path("person/<int:pk>/edit/", views.person_update, name="person_update"),
    path("person/<int:pk>/delete/", views.person_delete, name="person_delete"),
]
