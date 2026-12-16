import io

from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from PIL import Image, UnidentifiedImageError


def open_uploaded_image(request):
    upload = request.FILES.get("image")
    if upload is None:
        return None, JsonResponse(
            {"detail": "Send the image in the multipart field 'image'"}, status=400
        )
    try:
        return Image.open(upload), None
    except UnidentifiedImageError:
        return None, JsonResponse({"detail": "Unsupported image file"}, status=400)


@require_POST
def get_resolution(request):
    image, error = open_uploaded_image(request)
    if error:
        return error
    width, height = image.size
    return JsonResponse({"width": width, "height": height})


@require_POST
def convert_grayscale(request):
    image, error = open_uploaded_image(request)
    if error:
        return error
    buffer = io.BytesIO()
    image.convert("L").save(buffer, format="PNG")
    return HttpResponse(buffer.getvalue(), content_type="image/png")
