from django.urls import path
from . import views
urlpatterns=[
    path('first/',views.FirstCBV.as_view(),name='homeurl'),
    path('insert/',views.InsertView.as_view(),name='inserturl'),
    path('select/',views.SelectView.as_view(),name='selecturl'),
    path('update/<int:pk>/',views.ModifyView.as_view(),name='updateurl'),
    path('insertform/',views.InsertForm.as_view(),name='insertformurl'),
    path('session/',views.SessionView.as_view())
]