from django.urls import path
#from . import views
from .views import PostDetailView, PostListView

urlpatterns = [
    #path('', views.home, name='home'),
    path('', PostListView.as_view(), name='home'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
]        