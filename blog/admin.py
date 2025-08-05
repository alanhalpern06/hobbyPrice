from django.contrib import admin
from blog.models import Post

class ListandoPosts(admin.ModelAdmin):
    list_display = ("id","nome","legenda","publicado")
    list_display_links = ("id","nome")
    search_fields = ("nome",)
    list_filter = ("categoria","usuario",)
    list_editable = ("publicado",)
    list_per_page =10

admin.site.register(Post,ListandoPosts)
# Register your models here.
