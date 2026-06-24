from django.urls import path
from . import views

app_name = 'subjects'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('list/', views.SubjectListView.as_view(), name='list'),
]
