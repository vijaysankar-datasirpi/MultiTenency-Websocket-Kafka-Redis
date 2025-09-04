from django.shortcuts import render
import bcrypt
from .models import Users
from rest_framework.response import Response
from .serializer import userSerializer
from rest_framework.decorators import api_view
from Token.views import getToken

@api_view(['POST'])
def register_user(request):

    print("RAW DATA:", request.body)
    print("PARSED DATA:", request.data)


    data=request.data
    if not data.get('username') or not data.get('password'):
        return Response({"Error": "Username and password are required"}, status=400)
    data["password"]=bcrypt.hashpw(data.get("password").encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    serializer=userSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({"Message":"Success"},status=200)
    else:
        print(serializer.errors)
        return Response({"Error": serializer.errors}, status=400)

@api_view(['POST'])
def check_user(request):
    data=request.data
    username=data.get('username')
    password=data.get('password')
    tenant= request.tenant.schema_name    
    try:
        user=Users.objects.get(username=username)
    except:
        return Response({"Error":"Invalid Username"},status=400)
    if bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
        token=getToken(user.id,user.username,tenant)
        return Response({"message":"Success"},status=200,headers={"token":token})
    else:
        return Response({"message":"Failed"},status=400)