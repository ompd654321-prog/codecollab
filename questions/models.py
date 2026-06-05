from django.db import models

class Question(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    sample_input = models.TextField()

    sample_output = models.TextField()

    difficulty = models.CharField(max_length=20)

    def __str__(self):
        return self.title