from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect

from django.db.models import Q

from blog.forms import PostForm
from blog.models import Article, Comment, ArticleCategory


def post_list(request):
    articles = Article.objects.all().order_by('-created_at')
    categories = ArticleCategory.objects.all().order_by('nom')

    context = {
        'articles': articles,
        'categories': categories,
    }

    return render(request, 'feed.html', context=context)

def post_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    return render(request, 'detail.html', {'article': article})

@login_required
def likes(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if request.user in article.likes.all():
        article.likes.remove(request.user)
        liked = False
    else:
        article.likes.add(request.user)
        liked = True

    return JsonResponse({
        'liked': liked,
        'total_likes': article.total_likes()
    })


@login_required
def add_comment(request, post_id):
    article = get_object_or_404(Article, id=post_id)

    if request.method == 'POST':
        content = request.POST.get('contenu')
        parent_id = request.POST.get('parent_id')

        Comment.objects.create(
            article=article,
            user=request.user,
            contenu=content,
            parent_id=parent_id if parent_id else None
        )

    return redirect('post_detail', slug=article.slug)


def new_post(request):
    categories = ArticleCategory.objects.all()
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('blog_list')
    else:
        form = PostForm()

        context = {
            'form': form,
            'categories': categories,
        }
    return render(request, 'post_form.html', context=context)

def edit_post(request, id):
    article = get_object_or_404(Article, id=id)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            article = form.save()
            article.save()
            return redirect('post_detail', slug=article.slug)
    else:
        form = PostForm(instance=article)

    context = {
        'article': article,
        'form': form
    }
    return render(request, 'post_form.html', context)

def delete_post(request, id):
    article = get_object_or_404(Article, id=id)
    if request.method == 'POST':
        article.delete()
        return redirect('blog_list')
    return render(request, 'delete_post.html', {'article': article})

