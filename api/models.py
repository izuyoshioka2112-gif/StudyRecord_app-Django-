from django.db import models

# Create your models here.


# デフォルトでnull = falseらしい
class UserInfo(models.Model):
    loginId = models.DateTimeField(max_length=30)
    password = models.DateTimeField(max_length=255)
