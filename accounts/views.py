from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def Home(request):
    return HttpResponse("""<h1>Welcome to Home Page</h1>
                        <br>
                        <h2>this page is the home page of the running server, it developed only for the learning purpose</h2>""")

def About(request):
    return HttpResponse("It is the about page")


def profile(request):
    return render(request,"accounts/template.html")