from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializer import PatientSerializer
from .models import Patient

# Create your views here.
@api_view(['POST'])
def add_user(request):
    serializer = PatientSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"User data saved"}, 201)

    return Response({"Invalid data"}, 400)

@api_view(['GET'])
def get_user(request):
    data = Patient.objects.all()
    serializer = PatientSerializer(data, many=True)
    return Response(serializer.data)

@api_view(['PUT'])
def edit_user(request, id):
    try:
        data = Patient.objects.get(pk=id)
    except data.DoesNotExist:
        return Response("Data Not Found", 404)
    serializer = PatientSerializer(data, data=request.data)
    if serializer.is_valid():
        serializer.save()
    else:
        return Response({"not valid", 400})
    return Response({"User data saved", 201})


@api_view(['DELETE'])
def delete_user(request, id):
    try:
        data = Patient.objects.get(pk=id)
    except data.DoesNotExist:
        return Response("Data Not Found", 404)
    data.delete()
    return Response("Data is deleted", 200)