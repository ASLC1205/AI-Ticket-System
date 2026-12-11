
from rest_framework import serializers

from .models import (
    KnowledgeBaseCategory,
    FAQ,
    KnowledgeBaseArticle
)


class KnowledgeBaseCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = KnowledgeBaseCategory
        fields = '__all__'


class FAQSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )

    class Meta:
        model = FAQ
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']


class KnowledgeBaseArticleSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )
    author_name = serializers.CharField(
        source='author.username',
        read_only=True
    )

    class Meta:
        model = KnowledgeBaseArticle
        fields = '__all__'
        read_only_fields = [
            'id',
            'author',
            'created_at',
            'updated_at'
        ]
