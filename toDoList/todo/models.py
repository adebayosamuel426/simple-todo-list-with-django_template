from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class List(models.Model):
  name = models.TextField(max_length=20)
  date = models.DateTimeField(auto_now_add=True)
  userId = models.ForeignKey(User, on_delete=models.CASCADE, default=None)
