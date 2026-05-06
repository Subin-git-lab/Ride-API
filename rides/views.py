from django.http import Http404
from django.shortcuts import render
from rest_framework import viewsets, permissions
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.views import APIView

from rides.models import Ride
from rides.serializers import UserSerializer, RideSerializer



#register
class UserView(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer


#logout
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

class LogoutView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

#create rides
class CreateRide(viewsets.ModelViewSet):
    queryset=Ride.objects.all()
    serializer_class=RideSerializer
    permission_classes=[IsAuthenticated]
    def perform_create(self,serializer):
        serializer.save(rider=self.request.user)

#read single ride
class ReadRide(APIView):
    def get(self,request,pk):
        try:
            ride=Ride.objects.get(pk=pk)
        except:
            raise Http404()
        serializer=RideSerializer(ride)
        return Response(serializer.data,status=status.HTTP_200_OK)

#update ride
class UpdateRide(APIView):
    permission_classes=[IsAuthenticated]
    def put(self,request,pk):
        try:
            ride=Ride.objects.get(pk=pk)
            serializer=RideSerializer(ride,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        except Ride.DoesNotExist:
            raise Http404()

#accept
class AcceptRide(APIView):
    permission_classes=[IsAuthenticated]
    def post(self,request,pk):
        try:
            ride=Ride.objects.get(pk=pk)
            if ride.driver is not None:
                return Response({"error": "This ride has been already accepted"},status=status.HTTP_400_BAD_REQUEST)
            ride.driver=request.user
            ride.status='started'
            ride.save()
            serializer=RideSerializer(ride)
            return Response(serializer.data,status=status.HTTP_200_OK)
        except Ride.DoesNotExist:
            raise Http404()
