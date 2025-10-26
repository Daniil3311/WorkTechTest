"""
URL configuration for worktech project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from app.views import (
    ProjectViewSet,
    UsersView,
    Written_off_timeViews,
    ReportView,
    AuthorizationView,
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register(r"projects", ProjectViewSet)
router.register(r"users", UsersView)
router.register(r"written_off_timeViews", Written_off_timeViews)
# router.register(r'report', ReportView, basename='report')

from rest_framework.authtoken import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path(r"report", ReportView.as_view(), name="report"),
    # path("api-token-auth", views.obtain_auth_token),
]
