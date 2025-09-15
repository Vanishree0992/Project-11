from .views import register_view,trials_view, login_view, logout_view
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('therapy/', views.therapy, name='therapy'),
    path('about/', views.about, name='about'),
    path('meditation/', views.meditation, name='meditation'),
    path('contact/', views.contact, name='contact'),
    path('approach/', views.approach_form, name='approach_form'),
    path('payment/', views.payment_page, name='payment_page'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('trials/', views.trials_view, name='trials'),
    path('family-therapy/', views.family_therapy, name='family_therapy'),
]
