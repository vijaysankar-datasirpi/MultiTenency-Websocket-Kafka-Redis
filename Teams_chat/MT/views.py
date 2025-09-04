from django.shortcuts import render
import bcrypt

def check_user(request):
    username=request.username
    password=request.password
    password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())