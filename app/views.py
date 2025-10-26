from django.contrib.auth import login
from django.http import JsonResponse
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from rest_framework.decorators import permission_classes
from .permissions import IsManagerUser
from .models import Project, Users, Written_off_time
from .serializers import (
    ProjectSerializers,
    UsersSerializers,
    Written_off_timeSerializers,
    ReportSerializers,
)


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializers


class UsersView(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UsersSerializers


class Written_off_timeViews(viewsets.ModelViewSet):
    queryset = Written_off_time.objects.all()
    serializer_class = Written_off_timeSerializers


class AuthorizationView(APIView):
    def post(self, request):
        username = request.data.get("username")
        print(username)
        users = Users.objects.get(name=username)
        if users is not None:
            login(request, users)
            return JsonResponse({"detail": "Успешный вход"})
        else:
            return JsonResponse({"detail": "Неверные данные"}, status=400)


@permission_classes([IsManagerUser])
class ReportView(APIView):
    permission_classes = IsManagerUser

    # http://localhost:8000/report?project_id=1&start_date=2025-08-22&end_date=2025-08-28
    def get(self, request):
        if not request.user or not request.user.is_authenticated:
            return Response("Manager only access")
        else:
            project_id = request.query_params.get("project_id")
            start_date = request.query_params.get("start_date")
            end_date = request.query_params.get("end_date")

            queryset = (
                Written_off_time.objects.filter(
                    project=project_id, date__range=[start_date, end_date]
                )
                .values("user_id")
                .annotate(hours=Sum("quantity_hour"))
            )
            serializers = ReportSerializers(queryset, many=True)
            return Response(serializers.data)

    def post(self, request):
        project_id = request.data.get("project_id")
        start_date = request.data.get("start_date")
        end_date = request.data.get("end_date")

        queryset = (
            Written_off_time.objects.filter(
                project=project_id, date__range=[start_date, end_date]
            )
            .values("user_id")
            .annotate(hours=Sum("quantity_hour"))
        )
        serializer = ReportSerializers(queryset, many=True)
        return Response(serializer.data)