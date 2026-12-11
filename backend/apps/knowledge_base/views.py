
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.db.models import Q

from .models import (
    KnowledgeBaseCategory,
    FAQ,
    KnowledgeBaseArticle
)

from .serializers import (
    KnowledgeBaseCategorySerializer,
    FAQSerializer,
    KnowledgeBaseArticleSerializer
)


# 1. Category List and Create
class KnowledgeBaseCategoryListCreateAPIView(generics.ListCreateAPIView):
    queryset = KnowledgeBaseCategory.objects.all()
    serializer_class = KnowledgeBaseCategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return KnowledgeBaseCategory.objects.filter(is_active=True)

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminUser()]
        return [IsAuthenticated()]


# 2. FAQ List and Create
class FAQListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = FAQSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = FAQ.objects.filter(is_active=True)

        search = self.request.query_params.get('search')

        if search:
            queryset = queryset.filter(
                Q(question__icontains=search) |
                Q(answer__icontains=search)
            )

        return queryset

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminUser()]
        return [IsAuthenticated()]


# 3. FAQ Detail, Update and Delete
class FAQDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer
    permission_classes = [IsAdminUser]


# 4. Knowledge Base Article List and Create
class KnowledgeBaseArticleListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = KnowledgeBaseArticleSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = KnowledgeBaseArticle.objects.filter(
            is_published=True
        )

        search = self.request.query_params.get('search')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search)
            )

        return queryset

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminUser()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


# 5. Knowledge Base Article Detail
class KnowledgeBaseArticleDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = KnowledgeBaseArticleSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.method in ['GET', 'HEAD', 'OPTIONS']:
            return KnowledgeBaseArticle.objects.filter(
                is_published=True
            )

        return KnowledgeBaseArticle.objects.all()

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser()]
        return [IsAuthenticated()]
