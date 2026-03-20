from rest_framework.generics import CreateAPIView, ListAPIView, UpdateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils.timezone import now

from .models import Keyword, Flag
from .serializers import KeywordSerializer, FlagSerializer
from .services.scanner import run_scan


class KeywordCreateView(CreateAPIView):
    queryset = Keyword.objects.all()
    serializer_class = KeywordSerializer


class FlagListView(ListAPIView):
    queryset = Flag.objects.all().order_by('-score')
    serializer_class = FlagSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset


class FlagUpdateView(UpdateAPIView):
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer

    def perform_update(self, serializer):
        serializer.save(last_reviewed_at=now())


class ScanView(APIView):
    def post(self, request):
        try:
            mock_data = [
                {
                    "title": "Learn Django Fast",
                    "body": "Django is a powerful Python framework",
                    "source": "Blog A",
                    "last_updated": "2026-03-20T10:00:00Z"
                },
                {
                    "title": "Cooking Tips",
                    "body": "Best recipes for beginners",
                    "source": "Blog B",
                    "last_updated": "2026-03-20T10:00:00Z"
                }
            ]

            run_scan(mock_data)
            return Response({"message": "Scan completed"})

        except Exception as e:
            return Response({"error": str(e)}, status=500)