from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .agent import GapFinder
from .formatter import format_for_startup

@method_decorator(csrf_exempt, name='dispatch')
class GapView(APIView):

    def post(self, request):
        try:
            topic = request.data.get("topic")
            if not topic:
                return Response({"error": "Topic is required."}, status=status.HTTP_400_BAD_REQUEST)

            agent = GapFinder()
            result = agent.find_gaps(topic)
            
            # Format for startup-friendly display
            formatted_result = format_for_startup("gaps", topic, result)

            return Response({
                "topic": topic,
                "gaps": formatted_result,
                "raw_gaps": result,  # Include raw version
                "status": "success",
                "formatted": True
            })
        except Exception as exc:
            return Response({"error": str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
