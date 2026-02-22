from django.urls import path

from blog.views import likes, add_comment, post_list, post_detail, delete_post, new_post, edit_post

urlpatterns = [
    path('', post_list, name='blog_list'),
    path('create/', new_post, name='new_post'),
    path('edit/<int:id>/', edit_post, name='edit_post'),
    path('delete/<int:id>/', delete_post, name='delete_post'),
    path('<slug:slug>/', post_detail, name='post_detail'),
    path('<int:post_id>/like/', likes, name='post_like'),
    path('<int:post_id>/comment/', add_comment, name='add_comment'),
]