from typing import cast

from rest_framework.generics import ListAPIView
from rest_framework.request import Request
from django.utils import timezone

from coding_quiz.models import StudentDailyProgress
from coding_quiz.serializers import StudentDailyProgressSerializer


class DailyProgressListView(ListAPIView):
    serializer_class = StudentDailyProgressSerializer

    def get_queryset(self):  # type: ignore[override]
        request = cast(Request, self.request)
        date = request.query_params.get('date', str(timezone.now().date()))
        return StudentDailyProgress.objects.filter(date=date)
