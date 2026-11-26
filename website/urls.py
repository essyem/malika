from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('api/leads/submit/', views.submit_lead, name='submit_lead'),
    path('leads/', views.leads_dashboard, name='leads_dashboard'),
    path('leads/<int:lead_id>/update/', views.update_lead_status, name='update_lead_status'),
]
