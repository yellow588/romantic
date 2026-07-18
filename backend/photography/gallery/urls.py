from django.urls import path
from . import views

urlpatterns = [
    path('csrf/', views.CSRFView.as_view(), name='csrf'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('works/', views.PhotoWorkListCreateView.as_view(), name='work-list'),
    path('works/<int:pk>/', views.PhotoWorkDetailView.as_view(), name='work-detail'),
]