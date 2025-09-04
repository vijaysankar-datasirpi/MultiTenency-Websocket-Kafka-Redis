from django.shortcuts import render
import jwt
import datetime

def getToken(id,username,tenant):
    SecretKey='PyJWT'
    payload={
        'id':id,
        'username':username,
        'tenant':tenant,
        'exp':datetime.datetime.utcnow()+datetime.timedelta(minutes=30)
    }
    token = jwt.encode(payload, SecretKey, algorithm="HS256")
    print("token : "+token)
    return token