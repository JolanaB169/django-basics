from django.shortcuts import render, redirect
from django.http import HttpResponse
import random


# Create your views here.
def home(request):
    return HttpResponse("Hello, World!")

def home2(request):
    return render(request, 'home2.html')

def hello(request):
    return HttpResponse("Hello ")

def hello2(request):
    number = random.randint(1, 100)
    return HttpResponse(f"Hello {number} ")

def numbers(request, number):
    return HttpResponse(f"Hello {number} ")

def numbers2(request, number):
    return render(request, 'home22.html', {'number': number})

def numbers3(request):
    number = random.randint(1, 100)
    return render(request, 'numbers3.html', {'number': number})

def random_numbers(request, start, end, turns):
    numbers = [random.randint(start, end) for _ in range(turns)]
    return render(request, 'random_numbers.html', {'numbers': numbers})

def test_redirect(request):
    print("TEST")
    return redirect('random', 50,100,3)