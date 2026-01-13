from rest_framework import serializers
from api_sample.models import StudentModel


class Studentserializers(serializers.ModelSerializer):

    class Meta:

        model = StudentModel

        fields = "__all__"



