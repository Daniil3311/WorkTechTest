from .models import Project, Users, Written_off_time
from rest_framework import serializers


class ProjectSerializers(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = "__all__"


class UsersSerializers(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ["name", "status", "password"]

    def validate_status(self, value):
        if str(value) not in ["user", "manager"]:
            raise serializers.ValidationError("Ты кто? Где user или manager?")
        return value


class Written_off_timeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Written_off_time
        fields = "__all__"


class ReportSerializers(serializers.ModelSerializer):
    hours = serializers.IntegerField()
    user_id = serializers.IntegerField()

    # quantity_hour = serializers.IntegerField()
    class Meta:
        model = Written_off_time
        fields = ["hours", "user_id"]

    # start_date = serializers.DateField()
    # end_date = serializers.DateField()


class AuthorizationSerializers(serializers.ModelSerializer):
    name = serializers.CharField()

    class Meta:
        model = Users
        fields = ["name"]
