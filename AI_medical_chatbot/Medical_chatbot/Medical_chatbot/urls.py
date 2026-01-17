"""Medical_chatbot URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('user_reg/',views.user_register),
    path('doctor_reg/',views.doctor_register),
    path('pharmacist_reg/',views.pharmacist_register),
    path('log/',views.log),
    path('user_home/',views.user_home),
    path('admin_home/',views.admin_home),
    path('doctor_home/',views.doctor_home),
    path('pharmacist_home/',views.pharmacist_home),
    path('adm_view_users/',views.adm_view_users),
    path('adm_view_doc/',views.adm_view_doc),
    path('adm_view_pharma/',views.adm_view_pharma),
    path('approve_doctor/',views.approve_doctor),
    path('reject_doctor/',views.reject_doctor),
    path('accept_pharma/',views.accept_pharma),
    path('reject_pharma/',views.reject_pharma),
    path('users_view_doc/',views.users_view_doc),
    path('book_doctor/',views.book_doctor),
    path('doc_view_bookings/',views.doc_view_bookings),
    path('accept_bookings/',views.accept_bookings),
    path('decline_booking/',views.decline_booking),
    path('add_products/',views.add_products),
    path('view_products/',views.view_products),
    path('delete_product/',views.delete_product),
    path('view_pharmacist/',views.view_pharmacist),
    path('user_view_products/',views.user_view_products),
    path('view_orders/',views.view_orders),
    path('pharma_view_orders/',views.pharma_view_orders),
    path('chat/',views.chat),
    path('udp/',views.udp),
    path('payment/',views.payment),
]
