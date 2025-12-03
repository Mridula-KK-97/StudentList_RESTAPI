from django.shortcuts import render,get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from .serializer import StudentSerializer

#1. List all students (GET)
@api_view(['GET'])
def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many = True)
    return Response(serializer.data)

#2. Add single or multiple students (POST)
@api_view(['POST'])
def add_student(request):
    is_many = isinstance(request.data, list)
    serializer = StudentSerializer(data=request.data, many = is_many)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['PUT'])
def update_student(request, id):
    student = get_object_or_404(Student,id=id)
    serializer = StudentSerializer(student,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"student updated succesffully"})
    return Response(serializer.errors)

@api_view(['DELETE'])
def delete_student(request,id):
    student = get_object_or_404(Student,id=id)
    student.delete()
    return Response({"message":"student deleted succesfully"})




