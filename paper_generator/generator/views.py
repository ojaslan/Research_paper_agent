from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .agent import PaperGenerator
from .formatter import format_for_startup

@method_decorator(csrf_exempt, name='dispatch')
class GeneratePaperView(APIView):

    def post(self, request):
        try:
            topic = request.data.get("topic")
            
            if not topic:
                return Response(
                    {"error": "Topic is required"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            agent = PaperGenerator()
            paper = agent.generate_paper(topic)
            
            # Format for startup-friendly display
            formatted_paper = format_for_startup("paper", topic, paper)
            
            return Response(
                {
                    "topic": topic,
                    "paper": formatted_paper,
                    "raw_paper": paper,  # Include raw version too
                    "status": "success",
                    "length": len(paper),
                    "formatted": True
                },
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": f"Paper generation failed: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
