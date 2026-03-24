from django.urls import path
from . import views
from .views import contact
urlpatterns = [
    path('packages/domestic/<str:state>/', views.domestic_packages, name='domestic_packages'),
    path('packages/international/<str:destination>/', views.international_packages, name='international_packages'),
    path('custom-package/<str:destination>/', views.custom_package, name='custom_package'),
    path('book-package/', views.book_package, name='book_package'),
     path('contact/', views.contact, name='contact'),
]