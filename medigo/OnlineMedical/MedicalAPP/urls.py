from django.urls import path
from . import views
urlpatterns = [
    path('show/',views.show_views),
    path('add/', views.add_views),
    path('update/<i>/', views.update_views, name="update"),
    path('delete/<i>/', views.delete_views,name="delete"),
]
