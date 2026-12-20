from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Post


class PostModelTest(TestCase):
    def test_str_representation(self):
        # 1. Arrange (準備)
        user = User.objects.create_user(username="testuser", password="password")
        post = Post.objects.create(
            author=user,
            content="This is a test post that is very long.",
        )

        # 2. Act (実行)
        str_output = str(post)

        # 3. Assert (検証)
        self.assertEqual(str_output, "testuser: This is a test post...")


class PostViewTest(TestCase):
    def test_post_list_status_code(self):
        # 1. Arrange (準備)
        url = reverse("sns:post_list")

        # 2. Act (実行)
        response = self.client.get(url)

        # 3. Assert (検証)
        self.assertEqual(response.status_code, 200)
