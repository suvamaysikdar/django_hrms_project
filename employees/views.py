from django.http import HttpResponse

def home(request):
    return HttpResponse("Employee app is working!")
