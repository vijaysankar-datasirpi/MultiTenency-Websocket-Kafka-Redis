from django.db import models

class Users(models.Model):
    name=models.CharField(max_length=50)
    username=models.CharField(max_length=50,unique=True)
    password=models.CharField(max_length=255)

class Messages(models.Model):
    sender_id=models.IntegerField(models.ForeignKey("Users", verbose_name=("Sender"), on_delete=models.CASCADE))
    reciever_id=models.IntegerField(models.ForeignKey("Users", verbose_name=("Reciever"), on_delete=models.CASCADE))
    message=models.CharField(max_length=10000)