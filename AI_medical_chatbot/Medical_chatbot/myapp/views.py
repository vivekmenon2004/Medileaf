from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth import authenticate
from django.contrib import messages
from .models import *
from django.http import Http404
from datetime import datetime
import os

# Create your views here.


def index(request):
    return render(request, "index-03.html")


def doctor_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        mobile_number = request.POST.get("mobile_number")
        password = request.POST.get("password")
        address = request.POST.get("address")
        medical_license_number = request.POST.get("medical_license_number")
        specialization = request.POST.get("specialization")
        image = request.FILES["image"]

        # Check if the email already exists in the User model
        if Login.objects.filter(username=email).exists():
            messages.error(request, "User already exists")
        else:
            new_user = Login.objects.create_user(
                username=email,
                password=password,
                viewPass=password,
                email=email,
                first_name=username,
                is_active=0,
                userType="Doctor",
            )
            new_user.save()

            # Create a DoctorReg object and associate it with the new User
            doctor_info = DoctorReg.objects.create(
                name=username,
                email=email,
                phone=mobile_number,
                address=address,
                image=image,
                pharmacy_license_number=medical_license_number,
                specialization=specialization,
                loginid=new_user,
            )
            doctor_info.save()

            messages.success(
                request, "Doctor registration successful. You can now log in."
            )
            return redirect("/log")
    return render(request, "doctor_reg.html")


def pharmacist_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        mobile_number = request.POST.get("mobile_number")
        password = request.POST.get("password")
        address = request.POST.get("address")
        pharmacy_license_number = request.POST.get("medical_license_number")
        pharmacy_name = request.POST.get("Pharmacy_Name")
        image = request.FILES["image"]

        if Login.objects.filter(username=email).exists():
            messages.error(request, "User already exists")
        else:
            new_user = Login.objects.create_user(
                username=email,
                password=password,
                viewPass=password,
                email=email,
                first_name=username,
                is_active=0,
                userType="Pharmacist",
            )
            new_user.save()

            user_info = PharmacistReg.objects.create(
                name=username,
                email=email,
                phone=mobile_number,
                address=address,
                image=image,
                loginid=new_user,
                pharmacy_license_number=pharmacy_license_number,
                pharmacy_name=pharmacy_name,
            )
            user_info.save()

            messages.success(request, "Registration successful. You can now log in.")
            return redirect("/log")

    return render(request, "pharmacist_reg.html")


def user_register(request):
    current_date = datetime.today().strftime("%Y-%m-%d")
    print(current_date)
    if request.POST:
        fname = request.POST["name"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        address = request.POST["address"]
        password = request.POST["password"]
        image = request.FILES["image"]

        if Login.objects.filter(username=email).exists():
            messages.error(request, "User already exists")
        else:
            logUser = Login.objects.create_user(
                username=email,
                password=password,
                userType="User",
                viewPass=password,
                is_active=1,
            )
            logUser.save()

            userReg = UserReg.objects.create(
                name=fname,
                email=email,
                phone=phone,
                address=address,
                loginid=logUser,
                image=image,
            )
            userReg.save()
            messages.error(request, "Successfully created")

    return render(request, "register.html")


def log(request):
    if request.POST:
        email = request.POST["email"]
        passw = request.POST["password"]
        user = authenticate(username=email, password=passw)

        if user is not None:
            print(user)
            if user.userType == "Administrator":
                messages.info(request, "Login Success")
                return redirect("/admin_home")

            elif user.userType == "Doctor":
                id = user.id
                email = user.username
                userType = user.userType
                request.session["uid"] = id
                request.session["type"] = userType
                request.session["email"] = email
                messages.info(request, "Login Success")
                return redirect("/doctor_home")

            elif user.userType == "Pharmacist":
                id = user.id
                email = user.username
                userType = user.userType
                request.session["uid"] = id
                request.session["type"] = userType
                request.session["email"] = email
                messages.info(request, "Login Success")
                return redirect("/pharmacist_home")

            elif user.userType == "User":
                id = user.id
                email = user.username
                userType = user.userType
                request.session["uid"] = id
                request.session["type"] = userType
                request.session["email"] = email
                messages.info(request, "Login Success")
                return redirect("/user_home")

            else:
                messages.info(request, "type Not Defined")

        else:
            messages.error(request, "Invalid Credentials")
    return render(request, "login.html")


def user_home(request):
    return render(request, "User/index.html")


def admin_home(request):
    return render(request, "Admin/index.html")


def doctor_home(request):
    return render(request, "Doctor/index.html")


def pharmacist_home(request):
    return render(request, "Pharmacist/index.html")

def udp(request):
    login_object = Order.objects.filter(id=1).update(pid=1)
    return HttpResponse("edited")

def adm_view_users(request):
    view=UserReg.objects.all()
    return render(request, "Admin/view_users.html",{"view":view})

def adm_view_doc(request):
    view=DoctorReg.objects.all()
    return render(request, "Admin/view_doctors.html",{"view":view})

def adm_view_pharma(request):
    view=PharmacistReg.objects.all()
    return render(request, "Admin/view_pharmacist.html",{"view":view})

def approve_doctor(request):
    did=request.GET.get('did')
    did=Login.objects.filter(id=did).update(is_active=1)
    return redirect("/adm_view_doc")

def reject_doctor(request):
    did=request.GET.get('did')
    did=Login.objects.filter(id=did).delete()
    return redirect("/adm_view_doc")

def accept_pharma(request):
    did=request.GET.get('pid')
    did=Login.objects.filter(id=did).update(is_active=1)
    return redirect("/adm_view_pharma")

def reject_pharma(request):
    did=request.GET.get('pid')
    did=Login.objects.filter(id=did).delete()
    return redirect("/adm_view_pharma")


def users_view_doc(request):
    view=DoctorReg.objects.all()
    print(view)
    return render(request,"User/view_doctors.html",{"view":view})

def book_doctor(request):
    uid=request.session['uid']
    Uid=UserReg.objects.get(loginid=uid)
    
    did=request.GET.get('did')
    Doc=DoctorReg.objects.get(loginid=did)
    Did=DoctorReg.objects.filter(loginid=did)
    
    if request.POST:
        date=request.POST.get('date')
        time=request.POST.get('time')
        desc=request.POST.get('desc')
        
        ins=Appointments.objects.create(did=Doc,uid=Uid,date=date,time=time,desc=desc,status='Booked')
        ins.save()
        messages.success(request,"Booked Successfully")
        return redirect("/users_view_doc")
    return render(request, "User/book_doctor.html",{"view":Did})

def doc_view_bookings(request):
    uid=request.session['uid']
    Doc=DoctorReg.objects.get(loginid=uid)
    view=Appointments.objects.filter(did=Doc)
    return render(request,"Doctor/view_doc_bookings.html",{"view":view})

def accept_bookings(request):
    bid=request.GET.get('bid')
    Bid=Appointments.objects.filter(id=bid,status="Booked").update(status='Accepted')
    messages.success(request,"Booking Approved")
    return redirect("/doc_view_bookings")

def decline_booking(request):
    bid=request.GET.get('bid')
    Bid=Appointments.objects.filter(id=bid).delete()
    messages.success(request,"Booking Declined")
    return redirect("/doc_view_bookings")

        
def chat (request):
    import chatgui
    
    return redirect("/user_home")


def add_products(request):
    uid=request.session['uid']
    Pid=PharmacistReg.objects.get(loginid=uid)
    if request.POST:
        name=request.POST.get('product_name')
        price=request.POST.get('price')
        desc=request.POST.get('desc')
        qty=request.POST.get('qty')
        image = request.FILES["image"]
        
        
        ins=Products.objects.create(name=name,price=price,desc=desc,qty=qty,image=image,pid=Pid)
        ins.save()
        messages.success(request,"New Products Added")
        return redirect("/add_products")
    
    return render(request,"Pharmacist/add_products.html")

def view_products(request):
    uid=request.session['uid']
    Pid=PharmacistReg.objects.get(loginid=uid)
    view=Products.objects.filter(pid=Pid)
    return render(request,"Pharmacist/view_products.html",{"view":view})

def delete_product(request):
    pid=request.GET.get('bid')
    Dele=Products.objects.filter(id=pid).delete()
    messages.success(request,"Product Deleted")
    return redirect('/view_products')

def view_pharmacist(request):
    view=view=PharmacistReg.objects.filter(loginid__is_active=True)
    return render(request,"User/view_pharmacist.html",{"view":view})

def user_view_products(request):
    uid=request.session['uid']
    Uid=UserReg.objects.get(loginid=uid)
    pid=request.GET.get('pid')
    Prid=PharmacistReg.objects.get(id=pid)
    view=Products.objects.filter(pid=pid)
    print(view)
    
    if request.POST:
        pid=request.POST.get('pid')
        print(pid)
        Pid=Products.objects.get(id=pid)
        price=request.POST.get('price')
        
        ins=Order.objects.create(Pharmacist=Prid,pid=Pid,price=price,uid=Uid)
        ins.save()
        messages.success(request,"Order Placed")
        return redirect("/view_pharmacist")
        
    return render(request,"User/view_products.html",{"view":view})
def payment(request):
    pid = request.GET.get('pid')
    product = Products.objects.get(id=pid)
    if request.POST:
        obj=Order.objects.filter(pid=pid).update(status="Paid")
        return redirect("/view_orders")
        
    # Payment logic here
    return render(request, 'User/payment_page.html', {'product': product})


def view_orders(request):
    uid=request.session['uid']
    Uid=UserReg.objects.get(loginid=uid)
    view=Order.objects.filter(uid=Uid,status="Ordered")
    print(Uid)
    return render(request,"User/orders.html",{"view":view})

def pharma_view_orders(request):
    uid=request.session['uid']
    Uid=PharmacistReg.objects.get(loginid=uid)
    view=Order.objects.filter(Pharmacist=Uid)
    print(Uid)
    return render(request,"Pharmacist/orders.html",{"view":view})