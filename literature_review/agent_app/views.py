from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .agent import LiteratureAgent
from .formatter import format_for_startup

@method_decorator(csrf_exempt, name='dispatch')
class LiteratureReviewView(APIView):

    def post(self, request):
        try:
            topic = request.data.get("topic")
            domain = request.data.get("domain")

            if not topic:
                return Response({"error": "Topic is required."}, status=status.HTTP_400_BAD_REQUEST)

            agent = LiteratureAgent()
            result = agent.generate_review(topic, domain)
            
            # Format for startup-friendly display
            formatted_result = format_for_startup("review", topic, result)

            return Response({
                "topic": topic,
                "review": formatted_result,
                "raw_review": result,  # Include raw version
                "status": "success",
                "formatted": True
            })
        except Exception as exc:
            return Response({"error": str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
