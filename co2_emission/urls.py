"""
URL configuration for co2_emission project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from vehicle import views as mainView

urlpatterns = [
    path('admin/', admin.site.urls),      
    path('',mainView.index),
    path('predict',mainView.predict,name='predict'),
    path("", mainView.index, name="index"),
    path("AdminLogin/", mainView.adminlogin, name="AdminLogin"),
    path("UserLogin/", mainView.userlogin, name="UserLogin"),
    path("UserRegister/", mainView.userregistration, name="UserRegister"),
    path("userhome/", mainView.userhome, name="userhome"),
    path("datasetview/", mainView.datasetview, name="datasetview"),
    path("training_view/", mainView.training_view, name="training_view"),
    
    path("adminlogin/", mainView.adminlogin, name='adminlogin'),
    path('adminhome',mainView.adminhome,name='adminhome'),
    path('reg_user',mainView.viewregisterusers,name='reg_user'),
    path('ActivaUsers/', mainView.active, name='ActivaUsers'),

]






# from django.contrib import admin
# from django.urls import include, path

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('vehicle/', include('vehicle.urls')),  
# ]


