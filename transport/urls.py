from django.urls import path
from . import views

urlpatterns = [
    path('buses/', views.bus_list, name='bus_list'),
    path('buses/delete/<int:id>/', views.delete_bus, name='delete_bus'),
    path('bus/add/', views.add_bus, name='add_bus'),
    path('attendance/', views.mark_attendance, name='mark_attendance'),
    path('route/add/', views.add_route, name='add_route'),

]
