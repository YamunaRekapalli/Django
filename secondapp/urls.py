from django .urls import path
from .import views 

urlpatterns = [
    path('hello/',views.info),
    path('wish/',views.wishes),
    path('calculator/',views.calculator), 
    path('mtable/',views.mathtable),
]