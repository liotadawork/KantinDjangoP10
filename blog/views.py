from django.shortcuts import render, get_object_or_404

# ---------------------------------------------------------------------
# [LANGKAH 5] VIEWS DJANGO ORM (LIST + SEARCH + FILTER + DETAIL + ABOUT)
# Fungsi : Mengambil artikel dari SQLite memakai ORM & mengirim ke HTML
# Aksi   : Tempel (paste) kode Langkah 5 tepat di bawah garis ini:
# ---------------------------------------------------------------------
from .models import Category, Post

def post_list(request):
    cari = request.GET.get('cari', '')
    kat = request.GET.get('kategori', '')

    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    if cari:
        posts = posts.filter(title__icontains=cari)
    if kat:
        posts = posts.filter(category__slug=kat)

    context = {
        'posts': posts,
        'categories': Category.objects.all(),
        'total': Post.objects.filter(is_published=True).count(),
        'cari': cari,
        'kat': kat,
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, id):
    post = get_object_or_404(Post, id=id, is_published=True)
    return render(request, 'blog/post_detail.html', {'post': post})

def about(request):
    return render(request, 'blog/about.html')