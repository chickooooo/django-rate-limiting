from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework.throttling import AnonRateThrottle, ScopedRateThrottle


class CommonThrottlingView(APIView):
    throttle_classes = [AnonRateThrottle]

    def get(self, request) -> Response:
        data = {"status": "success"}
        return Response(
            data=data,
            status=status.HTTP_200_OK,
        )


class CustomThrottlingView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "high_freq"

    def get(self, request) -> Response:
        data = {"status": "success"}
        return Response(
            data=data,
            status=status.HTTP_200_OK,
        )
