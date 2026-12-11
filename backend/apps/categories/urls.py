from django.urls import path

from .views import (
    CategoryCreateAPIView,
    CategoryListAPIView,
    CategoryDetailAPIView,
    CategoryUpdateAPIView,
    CategoryStatusAPIView,
)

urlpatterns = [
    path('create/', CategoryCreateAPIView.as_view(), name='category-create'),

    path('', CategoryListAPIView.as_view(), name='category-list'),

    path('<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),

    path('<int:pk>/update/', CategoryUpdateAPIView.as_view(), name='category-update'),

    path('<int:pk>/status/', CategoryStatusAPIView.as_view(), name='category-status'),
]