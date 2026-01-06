from django.http import JsonResponse
from .models import Post
from django.views.decorators.csrf import csrf_exempt
import json

def post_list(request):
    posts = Post.objects.all().values()
    return JsonResponse(list(posts), safe=False)

def post_detail(request, post_id):
    try:
        post = Post.objects.get(id=post_id)
        return JsonResponse({
            "id": post.id,
            "title": post.title,
            "content": post.content
        })
    except Post.DoesNotExist:
        return JsonResponse({"error": "Post not found"}, status=404)

@csrf_exempt
def post_create(request):
    if request.method == "POST":
        data = json.loads(request.body)
        post = Post.objects.create(
            title=data["title"],
            content=data["content"]
        )
        return JsonResponse({"message": "created", "id": post.id})
