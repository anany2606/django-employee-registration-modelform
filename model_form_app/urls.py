from model_form_app import views
from django.urls import path

urlpatterns = [
    path("",views.index_view)
]