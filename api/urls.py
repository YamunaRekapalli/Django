from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
routes = DefaultRouter()
routes.register('EmployeeViewSet',views.EmpViewSet,basename='employee')
urlpatterns = [
    path('Employees/',views.EmployeeAPI.as_view()),
    path('Employee/<int:pk>',views.ModifyEmpAPI.as_view()),
    path('CustomEmployee',views.CustomEmployeeAPI.as_view()),
    path('CustomEmployee/<int:pk>',views.CustomModifyEmpAPI.as_view()),
]
urlpatterns = urlpatterns+routes.urls