from django.shortcuts import render
import datetime, jwt
from apiApp.models import *
from apiApp.serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
# Create your views here.

#user registration
class RegistrationAPI(APIView):
    def post(self,request):
        obj = user_serializer(data=request.data)
        obj.is_valid(raise_exception=True)
        obj.save()
        return Response(obj.data)

#user login and token generation
class LoginAPI(APIView):
    def post(self,request):
        email = request.data['email']
        pswd = request.data['password']
        x = User.objects.filter(email=email).first()
        if x is None:
            raise AuthenticationFailed("User Not Found")
        if not x.check_password(pswd):
            raise AuthenticationFailed("Invalid Password")
        payload = {
            'id' : x.id,
            'exp' : datetime.datetime.utcnow() + datetime.timedelta(minutes=60),
            'iat' : datetime.datetime.utcnow()
        }
        token = jwt.encode(payload,'secret',algorithm='HS256')
        response = Response()
        response.set_cookie(key='jwt',value=token,httponly=True)
        response.data = {
            "Your Token is " : token
        }
        return response

#view user data
class Userview(APIView):
    def get(self,request):
        token = request.COOKIES.get('jwt')
        if not token:
            raise AuthenticationFailed("Unauthenticated")
        try:
            payload = jwt.decode(token,'secret',algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token Expired")
        user = User.objects.filter(id=payload['id']).first()
        obj = user_serializer(user)
        return Response(obj.data)

class RideAPI(APIView):
    def post(self, request): #create a new ride
        token = request.COOKIES.get('jwt')
        if not token:
            raise AuthenticationFailed("Unauthenticated")
        try:
            payload = jwt.decode(token, 'secret', algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token Expired")

        serializer = ride_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def get(self, request): #list all rides
        rides = Ride.objects.all()
        serializer = ride_serializer(rides, many=True)
        return Response(serializer.data)

    def get(self, request, id): #view details of single ride
        ride = Ride.objects.filter(id=id).first()
        if not ride:
            return Response({"error": "Ride not found"}, status=404)
        serializer = ride_serializer(ride)
        return Response(serializer.data)

class RideStatusAPI(APIView):
    def patch(self, request, id):
        ride = Ride.objects.filter(id=id).first()
        if not ride:
            return Response({"error": "Ride not found"})
        ride.status = request.data.get('status')
        ride.updated_at = datetime.datetime.now()
        ride.save()
        return Response({"message": "Ride status updated"})
