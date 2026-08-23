from rest_framework.viewsets import ModelViewSet

from .models import Category, Post, Comment

from .serializers import (CategorySerializer,PostSerializer,CommentSerializer,)


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PostViewSet(ModelViewSet):
    queryset = Post.objects.select_related('category').prefetch_related('comment_set')

    serializer_class = PostSerializer

    filterset_fields = ['category']


class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer