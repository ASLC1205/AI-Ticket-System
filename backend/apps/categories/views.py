from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Category
from .serializers import CategorySerializer
from apps.agents.permissions import IsAdmin


# Admin creates a category
class CategoryCreateAPIView(generics.CreateAPIView):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, IsAdmin]


# Admin, agents and customers view categories
class CategoryListAPIView(generics.ListAPIView):

    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        queryset = Category.objects.all()

        if self.request.user.role != 'ADMIN':
            queryset = queryset.filter(is_active=True)

        return queryset.order_by('name')


# Admin views one category
class CategoryDetailAPIView(generics.RetrieveAPIView):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, IsAdmin]


# Admin updates a category
class CategoryUpdateAPIView(generics.UpdateAPIView):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, IsAdmin]


# Admin activates or deactivates a category
class CategoryStatusAPIView(generics.UpdateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def update(self, request, *args, **kwargs):
        category = self.get_object()
        is_active = request.data.get('is_active')

        if not isinstance(is_active, bool):
            return Response(
                {'error': 'is_active must be true or false.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        category.is_active = is_active
        category.save(update_fields=['is_active', 'updated_at'])

        return Response({
            'message': 'Category status updated successfully.',
            'category_id': category.id,
            'is_active': category.is_active
        })