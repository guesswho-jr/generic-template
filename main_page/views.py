from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.authentication import SessionAuthentication
from django.views import View
from .serializers import UserSerializer
from django.http import HttpRequest
class CurrentUser(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    authentication_classes = (SessionAuthentication,)
    def get(self,request: HttpRequest):
        if self.request.user.is_authenticated:
            serializer = UserSerializer(request.user)
            totalData = {"userData": serializer.data, "is_authenticated": self.request.user.is_authenticated}
            if request.user.isFirstTime == True:
                totalData["isFirstTime"] = True
                request.user.isFirstTime = False
                request.user.save()
            return Response(totalData,status=status.HTTP_200_OK)
        else:
            return Response("Bad request",status=status.HTTP_400_BAD_REQUEST)
            