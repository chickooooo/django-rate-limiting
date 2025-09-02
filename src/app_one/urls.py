from django.urls import path
from app_one import views


urlpatterns = [
    path("common/", views.CommonThrottlingView.as_view()),
    path("custom/", views.CustomThrottlingView.as_view()),
]
