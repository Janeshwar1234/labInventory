from django.urls import path
from . import views

urlpatterns = [
    # Authentication URLs
    path('login_signup/', views.login_signup, name='login_signup'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot_password/', views.forgot_password, name='forgot_password'),
    
    # Page Views
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create_lab/', views.create_lab, name='create_lab'),
    path('edit_lab/', views.edit_lab, name='edit_lab'),
    path('view_lab/', views.view_lab, name='view_lab'),
    path('download_data/', views.download_data_view, name='download_data'),
    
    # API Endpoints
    path('api/inventory/', views.api_inventory, name='api-inventory'),
    path('api/labinventory/', views.api_inventory, name='api-labinventory'),
    path('api/create_lab/', views.api_create_lab, name='api-create-lab'),
]
