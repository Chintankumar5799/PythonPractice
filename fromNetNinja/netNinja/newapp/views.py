from django.shortcuts import render

from .models import Tour


# from django.http import HttpResponse

# Create your views here. by default its get request
# def index(request):
#     # return HttpResponse("Asia tour agency")
#     tours=Tour.objects.all()
#     context={'tours':tours}
#     return render(request, 'tour/index.html', context)


def index(request):
   return render(request, 'tour/index.html')
