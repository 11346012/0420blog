from django.contrib import admin
from .models import Post,User
from .models import Post
class PostAdmin(admin.ModelAdmin): # new
    list_display = (
    "title",
    "author",
    "body",
    )
admin.site.register(User)
admin.site.register(Post, PostAdmin) # new
 