from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')

def info_view(request):
    context = {
        'name': 'dachi',
        'surname': 'bebiasvili',
        'age': -10,
        'height': 267

    }
    return render(request, 'info.html', context)

def hobbies_view(request):
    context = {
        'hobbies': ['pc tamashi', 'ara swavla', 'ubralo tamashi'],
        'grade': 13
    }
    return render(request, 'hobbies.html', context)