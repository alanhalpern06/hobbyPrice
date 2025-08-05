from django.contrib import admin
from django.urls import path
from blog.views import homeBlog,single_post,buscar


urlpatterns = [
    path('',homeBlog, name='home'),
    path('single_post/<int:image_id>',single_post,name='single_post'),
    path('buscar',buscar,name="buscar")
] 