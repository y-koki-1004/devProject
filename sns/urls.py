from django.urls import path
from . import views

app_name = "sns"

urlpatterns = [
    # [演習用バグ3] テンプレート側から {% url 'post_list' %} で呼ばれるが、name が異なるため NoReverseMatch
    path("", views.post_list, name="post_list"),
    path("posts/<int:pk>/", views.post_detail, name="post_detail"),
]

