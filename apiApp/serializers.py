from rest_framework import serializers
from apiApp.models import *

class user_serializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','name','email','password']

        extra_kwargs = {
            'password': {'write_only':True}
            }
    def create(self,validated_data):
        password = validated_data.pop('password',None)
        instance = self.Meta.model(**validated_data)
        if password is not None:
            instance.set_password(password)
        instance.save()
        return instance


class ride_serializer(serializers.ModelSerializer):
    class Meta:
        model = Ride
        fields = "__all__"
        read_only_fields = ["id"]