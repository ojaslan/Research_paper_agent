import requests
from rest_framework.views import APIView
from rest_framework.response import Response


class FullResearchFlow(APIView):

    def post(self, request):
        topic = request.data.get("topic")

        lit = {"error": "Literature service unavailable"}
        gap = {"error": "Gap service unavailable"}
        paper = {"error": "Paper service unavailable"}

        try:
            lit_response = requests.post(
                "http://literature_review:8001/api/literature/review/",
                json={"topic": topic},
                timeout=120
            )
            lit_response.raise_for_status()
            lit = lit_response.json()
        except requests.RequestException as exc:
            lit = {"error": str(exc)}

        try:
            gap_response = requests.post(
                "http://gap_finder:8003/api/gap/analyze/",
                json={"topic": topic},
                timeout=120
            )
            gap_response.raise_for_status()
            gap = gap_response.json()
        except requests.RequestException as exc:
            gap = {"error": str(exc)}

        try:
            paper_response = requests.post(
                "http://paper_generator:8004/api/paper/generate/",
                json={"topic": topic},
                timeout=180
            )
            paper_response.raise_for_status()
            paper = paper_response.json()
        except requests.RequestException as exc:
            paper = {"error": str(exc)}

        return Response({
            "topic": topic,
            "literature": lit,
            "gaps": gap,
            "final_paper": paper
        })

