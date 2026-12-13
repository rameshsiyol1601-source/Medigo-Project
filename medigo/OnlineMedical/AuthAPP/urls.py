from django.urls import path
from . import views
urlpatterns = [
    path('login/', views.login_view),
    path('register/', views.register_view),
    path('',views.home),
    path('about/',views.about),
    path('contact/',views.contact),
    path('services/',views.services),
    path('terms/',views.terms)
]