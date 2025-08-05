from django.shortcuts import render,get_object_or_404
from blog.models import Post
# Create your views here.
def homeBlog(request):
    posts = Post.objects.order_by("publicado")
    return render(request,'blog/posts.html',{"postagens":posts})

def single_post(request, image_id):
    post = get_object_or_404(Post,pk=image_id)
    posts_recents = Post.objects.order_by("publicado")[:3]
    return render(request,'blog/single_post.html',{"post":post,"postagens":posts_recents})

def buscar(request):
    pass