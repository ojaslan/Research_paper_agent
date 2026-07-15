from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .pdf_utils import run_rp_summarizer


@csrf_exempt
def upload_pdf(request):
    if request.method == "POST":
        try:
            file = request.FILES.get("file")

            if not file:
                return JsonResponse({"error": "No file uploaded"}, status=400)

            result = run_rp_summarizer(file)

            return JsonResponse({
                "summary": result["summary"]
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)
