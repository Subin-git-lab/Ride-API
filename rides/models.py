from django.db import models
from django.contrib.auth.models import User


class Ride(models.Model):
    STATUS_CHOICES =[
        ('requested','Requested'),
        ('started','Started'),
        ('completed','Completed'),
        ('cancelled','Cancelled'),
    ]
    rider=models.ForeignKey(User,on_delete=models.CASCADE,related_name='rides_as_rider')
    driver=models.ForeignKey(User,on_delete=models.CASCADE,related_name='rides_as_driver',null=True,blank=True)
    pickup_location=models.CharField(max_length=100)
    dropoff_location=models.CharField(max_length=100)
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='requested')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.pickup_location