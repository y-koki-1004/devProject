from django.shortcuts import get_object_or_404, render
from .models import Post


def post_list(request):
    keyword = request.GET.get("q", "")
    # [printデバッグ練習用] ターミナルで変数の値を確認してみよう
    # print("==========", keyword)

    if keyword:
        # [演習用バグ1] モデル名のタイプミス (Post -> Pst) により NameError が発生
        posts = Post.objects.filter(content__icontains=keyword).order_by("-created_at")
    else:
        posts = Post.objects.all().order_by("-created_at")

    # [演習用バグ2] 存在しないテンプレート名を指定しているため TemplateDoesNotExist が発生
    # 正しくは "sns/post_list.html"
    return render(request, "sns/post_list.html", {
        "posts": posts,
        "keyword": keyword,
    })


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "sns/post_detail.html", {
        "post": post,
    })
