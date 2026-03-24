from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def domestic(request):
    return render(request, 'domestic.html')

def kerala(request):
    return render(request, 'states/kerala.html')

def tamilnadu(request):
    return render(request, 'states/tamilnadu.html')
def karnataka(request):
    return render(request, 'states/karnataka.html')
def mahara(request):
    return render(request, 'states/mahara.html')
def west(request):
    return render(request, 'states/west.html')