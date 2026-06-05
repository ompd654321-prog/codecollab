from django.db import models
from django.contrib.auth.models import User
from questions.models import Question

class Room(models.Model):

    room_code = models.CharField(max_length=10, unique=True)

    host = models.ForeignKey(User, on_delete=models.CASCADE)

    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    language = models.CharField(max_length=50)

    timer = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.room_code