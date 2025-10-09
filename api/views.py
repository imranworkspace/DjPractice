from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    print('I am homeview')
    a = 10/0
    return HttpResponse(f'<h3>this is home, divisible - {a}</h3>')

def user(request):
    print('user view called')
    context={'name':'imran'}
    return render(request,'user.html',context)

