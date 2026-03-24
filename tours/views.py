from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Package
from .models import Booking
from django.http import JsonResponse
from django.core.mail import send_mail
from.forms import ContactForm
def book_package(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        travelers = request.POST.get('travelers')
        destination = request.POST.get('destination') or request.GET.get('destination') or "Custom"
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        pickup = request.POST.get('pickup')
        drop = request.POST.get('drop')
        Places = request.POST.getlist('Places')
        transport = request.POST.get('transport')
        hotel = request.POST.get('hotel')
        food = request.POST.get('food')

        package_name = request.POST.get('package') or "Custom Package"
        package_type = request.POST.get('type')
        
        Booking.objects.create(
            name=name,
            email=email,
            phone=phone,
            package=package_name,
            package_type=package_type,
            destination=destination,
            travelers=travelers,
            start_date=start_date,
            end_date=end_date,
            pickup=pickup,
            drop=drop,
            transport=transport,
            hotel=hotel,
            food=food
        )
        message = f"""
New Booking Received

Name: {name}
Email: {email}
Phone: {phone}

Package: {package_name}
Type: {package_type}
Destination: {destination}
Travel Date:{start_date} to {end_date}
Travelers: {travelers}
Pickup: {pickup}
Drop: {drop}
Places to Visit:{",".join(Places)}
Transport: {transport}
Hotel: {hotel}
Food: {food}
"""
        send_mail(
            'Booking Confirmation',
            f'Your {package_name} booking is cofirmed.',
            'devaholidays.tours@gmail.com',
            [email],
            fail_silently=False,
        )
        send_mail(
            'New Booking - Deva Holidays',
            message,
            'devaholidays.tours@gmail.com',
            ['devaholidays.tours@gmail.com'],
            fail_silently=False,
        )

        return JsonResponse({'status': 'success'})
DOMESTIC = [
    "tamilnadu",
    "kerala",
    "andhra-pradesh",
    "maharashtra",
    "karnataka",
    "delhi"
]

INTERNATIONAL = [
    "bali",
    "singapore",
    "malaysia",
    "thailand"
]
def domestic_packages(request, state):
    destination = request.GET.get('destination')

    packages = Package.objects.filter(state__icontains=state)

    if destination:
        packages = packages.filter(destination__icontains=destination)

    return render(request, "package.html", {
        "packages": packages
    })
def international_packages(request, destination):
    if destination not in INTERNATIONAL:
        return HttpResponse("Invalid destination", status=400)

    packages = Package.objects.filter(destination=destination)
    date = request.GET.get('date')

    return render(request, "package.html", {
        "packages": packages,
        "destination": destination,
        "date": date
    })
def custom_package(request, destination):
    return render(request, "custom-package.html", {
        "destination": destination
    })
def contact(request):

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('contact')

    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})