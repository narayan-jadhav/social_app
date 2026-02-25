from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import UserRegisterForm, ProfileForm, PostForm
from .models import Profile, Post, Like, Comment, Follow


# ================= REGISTER =================
def register(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = ProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()

            messages.success(request, "Account created successfully!")
            return redirect('login')
    else:
        user_form = UserRegisterForm()
        profile_form = ProfileForm()

    return render(request, 'register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })


# ================= HOME / FEED =================
@login_required
def home(request):
    posts = Post.objects.all().order_by("-created_at")

    for post in posts:
        post.liked = Like.objects.filter(
            user=request.user,
            post=post
        ).exists()

    return render(request, "home.html", {"posts": posts})


# ================= CREATE POST =================
@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'create_post.html', {'form': form})


# ================= LIKE / UNLIKE =================
@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        post=post
    )

    if not created:
        like.delete()

    return redirect('home')


# ================= COMMENT =================
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        text = request.POST.get('text')

        Comment.objects.create(
            user=request.user,
            post=post,
            text=text
        )

    return redirect('home')


# ================= PROFILE =================
@login_required
def profile(request, user_id):
    user_profile = User.objects.get(id=user_id)

    posts = Post.objects.filter(user=user_profile).order_by('-created_at')

    followers_count = Follow.objects.filter(following=user_profile).count()
    following_count = Follow.objects.filter(follower=user_profile).count()

    is_following = False
    if request.user.is_authenticated:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=user_profile
        ).exists()

    context = {
        "user_profile": user_profile,
        "posts": posts,
        "followers_count": followers_count,
        "following_count": following_count,
        "is_following": is_following,
    }

    return render(request, "profile.html", context)
# def profile(request, user_id):
#     user_profile = get_object_or_404(User, id=user_id)

#     posts = Post.objects.filter(user=user_profile).order_by("-created_at")

#     followers_count = Follow.objects.filter(following=user_profile).count()
#     following_count = Follow.objects.filter(follower=user_profile).count()

#     is_following = False
#     if request.user.is_authenticated:
#         is_following = Follow.objects.filter(
#             follower=request.user,
#             following=user_profile
#         ).exists()

#     context = {
#         "user_profile": user_profile,
#         "posts": posts,
#         "followers_count": followers_count,
#         "following_count": following_count,
#         "is_following": is_following,
#     }

#     return render(request, "profile.html", context)


# ================= FOLLOW / UNFOLLOW =================
@login_required
def follow_unfollow(request, user_id):
    user_to_follow = get_object_or_404(User, id=user_id)

    if request.user == user_to_follow:
        return redirect("profile", user_id=user_id)

    follow_obj = Follow.objects.filter(
        follower=request.user,
        following=user_to_follow
    )

    if follow_obj.exists():
        follow_obj.delete()
    else:
        Follow.objects.create(
            follower=request.user,
            following=user_to_follow
        )

    return redirect("profile", user_id=user_id)
# def follow_toggle(request, user_id):
#     user_to_follow = get_object_or_404(User, id=user_id)

#     if request.user == user_to_follow:
#         return redirect('profile', user_id=user_id)

#     follow, created = Follow.objects.get_or_create(
#         follower=request.user,
#         following=user_to_follow
#     )

#     if not created:
#         follow.delete()

#     return redirect('profile', user_id=user_id)


# ================= EDIT POST =================
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)

    if request.method == "POST":
        post.caption = request.POST.get("caption")
        post.save()
        return redirect("home")

    return render(request, "edit_post.html", {"post": post})


# ================= DELETE POST =================
@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)

    if request.method == "POST":
        post.delete()

    return redirect("home")