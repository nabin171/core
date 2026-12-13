from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def nabin(request):
    people=[{
        "name":"nabin",
        "class":232,
        "rollno":34
    }
    ,{
        "name":"nabin",
        "class":232,
        "rollno":34
    },
    {
        "name":"nabin",
        "class":232,
        "rollno":34
    }
    ]
    return render(request,"home/index.html",context={'people':people})

def accounts2(request):
    return HttpResponse("<h2>hey this is hte accounts2 page</h2>")