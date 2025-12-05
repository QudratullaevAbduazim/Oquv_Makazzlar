from django.urls import path
from .views import category_page, learning_center_page, detail_page

urlpatterns = [
    path('', category_page, name='category_page'),
    path('learning_centre/<int:pk>/', learning_center_page, name='learning_center_page'),
    path('learning_centre/detail/<int:pk>/', detail_page, name='detail_page'),
]
