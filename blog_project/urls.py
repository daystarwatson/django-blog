"""
URL configuration for blog_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView,)

from rest_framework.routers import DefaultRouter

from todos.views import TodoListCreateView, TodoDetailView

from blog.views import CategoryViewSet, PostViewSet, CommentViewSet

from user_notes.views import NoteViewSet

from expenses.views import ExpenseViewSet

router = DefaultRouter()

router.register('categories', CategoryViewSet)
router.register('posts', PostViewSet)
router.register('comments', CommentViewSet)
router.register('notes', NoteViewSet, basename='note')
router.register('expenses', ExpenseViewSet, basename='expense')


urlpatterns = [
    path('admin/', admin.site.urls),

    # Step 2 Todo API
    path('api/todos/', TodoListCreateView.as_view()),
    path('api/todos/<int:pk>/', TodoDetailView.as_view()),

    # Step 3 Blog API + step 4 notes API
    path('api/', include(router.urls)),

    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]