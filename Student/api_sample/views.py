from django.shortcuts import render
from rest_framework.views import APIView
from api_sample.models import StudentModel
from api_sample.serializers import Studentserializers
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

# Create your views here.

# methods: get,post,put,patch,delete  >>> APIView  >>> views.py >>> rest_framework

#BASIC CRUD API

# Student data ListCreateView
# methods: get,post

class StudentListCreateView(APIView):

    def get(self,request):  # used to list all the data from database to the client as response

        student_details = StudentModel.objects.all() # get all objects from the Model

        serializer = Studentserializers(student_details,many=True) # to convert the objects into json

        return Response(serializer.data)

    def post(self,request):

        serializer = Studentserializers(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(status=status.HTTP_200_OK)

        return Response(status=status.HTTP_400_BAD_REQUEST)


# Student data UpdateRetrieveDeleteView
# methods : put,get,delete   >>> all requires id 

class StudentUpdateRetrieveDeleteView(APIView):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        student = get_object_or_404(StudentModel,id=id)

        serializer = Studentserializers(student,many=False)

        return Response(serializer.data,status=status.HTTP_200_OK)

    def put(self,request,**kwargs):

        id = kwargs.get("pk")

        student = get_object_or_404(StudentModel,id=id)

        serializer = Studentserializers(student,data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=status.HTTP_201_CREATED)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   # if not added or error

    def delete(self,request,**kwargs):

        id = kwargs.get("pk")

        student = get_object_or_404(StudentModel,id=id)

        student.delete()

        return Response({"message":"Object deleted successfully"},status=status.HTTP_200_OK)






