from xmlrpc.client import DateTime

from django.views.generic import DetailView, TemplateView,FormView
from django.shortcuts import render
from feed.forms import PostForm
from feed.models import Post
from django.contrib import messages
class HomePageView(TemplateView):
    template_name ="home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['post'] = Post.objects.all().order_by('-created_at')
        context['image'] = Post.objects.all()
        context['name'] = "M.Praveenraj"
        context[DateTime] = "2024-06-01"
        return context
    
    
class PostDetailView(DetailView):
    model = Post
    template_name = 'detail.html'

class PostCreateView(FormView):
    template_name = 'add.html'
    form_class = PostForm
    success_url='/'

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Post created successfully!")
        return super().form_valid(form)
        




# Create your views here.
