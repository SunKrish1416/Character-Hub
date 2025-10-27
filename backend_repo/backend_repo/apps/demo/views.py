# TODO There's certainly more than one way to do this task, so take your pick.
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from .models import Post
from .serializers import PostSerializer



class PostPagination(PageNumberPagination):
    page_size = 10  # Number of posts per page
    page_size_query_param = 'page_size'
    max_page_size = 100


class PostListView(generics.ListAPIView):
    serializer_class = PostSerializer
    pagination_class = PostPagination
    queryset = Post.objects.select_related('user').prefetch_related('comments__user').order_by('-timestamp')


"""
Follow-up Q: How to fetch 3 random comments instead of latest?

Answer: Modify the serializer's get_comments method to use:
obj.comments.order_by('?')[:3]
"""


"""
BASIC DOCUMENTATION - How to use the Posts endpoint:

1. Start the server: python manage.py runserver
2. Access the endpoint: GET /posts/
3. Example usage:
   - Browser: http://127.0.0.1:8000/posts/
   - curl: curl http://127.0.0.1:8000/posts/
   - Returns JSON list of posts with up to 3 latest comments each
"""
