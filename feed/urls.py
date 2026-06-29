from django.urls import path
from .views import HomePageView, PostDetailView,PostCreateView
app_name = 'feed'
urlpatterns = [
    path('' , HomePageView.as_view(), name='index'),
    path('post/<int:pk>/',PostDetailView.as_view(), name='detail'),
    path('post/create/', PostCreateView.as_view(), name='add'),
    
   
    
    
   
]