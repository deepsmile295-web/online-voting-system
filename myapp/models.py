from django.db import models
from django.contrib.auth.models import User


# Voter Profile
class Vote(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10, unique=True)
    has_voted = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


# Candidate Table
class Candidate(models.Model):

    name = models.CharField(max_length=100)
    party = models.CharField(max_length=100)
    votes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


# Election Table
class Election(models.Model):

    name = models.CharField(max_length=100)
    status = models.BooleanField(default=False)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    def __str__(self):
        return self.name