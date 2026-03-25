"""
URL configuration for onderzoekscompetenties project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from uploadzone import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home, name='home'),
    path('', views.home, name='home'),
    path('jury/aanmelden/', views.aanmeldenJury, name='aanmeldenJury'),
    path('leerling/aanmelden', views.aanmeldenLeerling, name='aanmeldenLeerling'),
    path('logout/', views.logout_user,name='logout_user'),
    path('leerling/uploadzone/', views.uploadzone, name='uploadzone'),
    path('leerling/registreer/', views.registreerLeerling,name='registreerLeerling'),
    path('leerling/', views.accountLeerling,name='accountLeerling'),
    path('jury/', views.accountJury,name='accountJury'),
    path('account/', views.account_redirect, name='account'),
    path('open-pdf/', views.open_pdf, name='open_pdf'),
    path('download-pdf/', views.download_pdf, name='download_pdf'),
]


