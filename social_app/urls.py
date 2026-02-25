from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('create/', views.create_post, name='create_post'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),

    # PROFILE
    path('profile/<int:user_id>/', views.profile, name='profile'),

    # FOLLOW / UNFOLLOW (ONLY ONE)
    path('follow/<int:user_id>/', views.follow_unfollow, name='follow_unfollow'),
    # path('follow/<int:user_id>/', views.follow_toggle, name='follow_toggle'),

    # POST EDIT & DELETE
    path('edit/<int:post_id>/', views.edit_post, name='edit_post'),
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),

    # LOGIN
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]

