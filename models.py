from django.db import models
from django.contrib.auth.models import User

class Driver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_online = models.BooleanField(default=False)
    is_busy = models.BooleanField(default=False)
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return self.user.username


class Order(models.Model):
    STATUS_CHOICES = [
        ("CREATED", "Created"),
        ("ASSIGNED", "Assigned"),
        ("COMPLETED", "Completed"),
    ]

    client = models.ForeignKey(User, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, null=True, blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="CREATED")
    created_at = models.DateTimeField(auto_now_add=True)
