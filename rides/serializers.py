from rest_framework import serializers
from django.contrib.auth.models import User

from rides.models import Ride


class RideSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ride
        fields = '__all__'
        # read_only_fields = ['rider', 'status']


class UserSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','email','password']

    def create(self, validated_data):
        user=User.objects.create_user(**validated_data)
        return user