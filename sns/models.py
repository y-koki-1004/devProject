from django.conf import settings
from django.db import models


class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    content = models.TextField()
    # [演習用バグ] makemigrations / migrate をしていない未反映カラム
    # 一覧表示や詳細表示で参照すると OperationalError が発生する
    status_badge = models.CharField(max_length=20, default="draft")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        short_content = self.content[:19] + "..." if len(self.content) > 19 else self.content
        return f"{self.author.username}: {short_content}"
