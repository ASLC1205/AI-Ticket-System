
from django.urls import path

from .views import (
    KnowledgeBaseCategoryListCreateAPIView,
    FAQListCreateAPIView,
    FAQDetailAPIView,
    KnowledgeBaseArticleListCreateAPIView,
    KnowledgeBaseArticleDetailAPIView,
)

urlpatterns = [
    # Categories
    path(
        'categories/',
        KnowledgeBaseCategoryListCreateAPIView.as_view(),
        name='knowledge-base-category-list-create'
    ),

    # FAQs
    path(
        'faqs/',
        FAQListCreateAPIView.as_view(),
        name='faq-list-create'
    ),
    path(
        'faqs/<int:pk>/',
        FAQDetailAPIView.as_view(),
        name='faq-detail'
    ),

    # Knowledge Base Articles
    path(
        'articles/',
        KnowledgeBaseArticleListCreateAPIView.as_view(),
        name='article-list-create'
    ),
    path(
        'articles/<int:pk>/',
        KnowledgeBaseArticleDetailAPIView.as_view(),
        name='article-detail'
    ),
]
