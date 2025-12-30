from django.shortcuts import render,redirect
from AdminApp.models import CategoryDB,VehicleDB
from RentalApp.models import ContactDB,BookingDB
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
import datetime
from django.contrib import messages

# Create your views here.
def admin_log_page(request):
    return render(request,'Admin_login.html')

def admin_login(request):
    if request.method == "POST":
        un = request.POST.get('username')
        pwd = request.POST.get('password')
        if User.objects.filter(username__contains=un).exists():
            x = authenticate(username=un,password=pwd)
            if x is not None:
                login(request, x)
                request.session['username']=un
                request.session['password']=pwd
                messages.success(request, "Welcome to VehicleRentSystem admin dashboard...!")
                return redirect(index)
            else:
                messages.warning(request, "Invalid password...!")
                return redirect(admin_log_page)
        else:
            messages.warning(request, "Invalid username...!")
            return redirect(admin_log_page)


def admin_logout(request):
    del request.session['username']
    del request.session['password']
    messages.success(request, "Logout Sucessfully...!")
    return redirect(admin_log_page)

def index(request):
    categories = CategoryDB.objects.count()
    products = VehicleDB.objects.count()
    x = datetime.datetime.now()
    d = x.day
    m = x.month
    y = x.year
    return render(request,'Index_page.html',{'categories':categories,'products':products,'x':x,'d':d,'m':m,'y':y})

def Add_Category(request):
    return render(request,'Add_Category.html')


def Save_Category(request):
    if request.method == "POST":
        c_name = request.POST.get('cname')
        des = request.POST.get('description')
        img = request.FILES['cimage']
        obj = CategoryDB(CategoryName=c_name, Description=des, Image=img)
        obj.save()
        return redirect(Add_Category)

def Display_Category(request):
    data = CategoryDB.objects.all()
    return render(request,'Display_Category.html',{'data':data})

def Category_Edit(request,c_id):
    data = CategoryDB.objects.get(id=c_id)
    return render(request,'Edit_Category.html',{'data':data})

def Update_Category(request,c_id):
    if request.method == "POST":
        c_name = request.POST.get('cname')
        des = request.POST.get('description')
        try:
            img = request.FILES['cimage']
            fs = FileSystemStorage()
            file = fs.save(img.name,img)
        except MultiValueDictKeyError:
            file = CategoryDB.objects.get(id=c_id).Image
        CategoryDB.objects.filter(id=c_id).update(CategoryName=c_name, Description=des, Image=file)
        return redirect(Display_Category)


def Delete_Category(request,c_id):
    x = CategoryDB.objects.get(id=c_id)
    x.delete()
    return redirect(Display_Category)

def Add_Vehicle(request):
    category = CategoryDB.objects.all()
    return render(request,'Add_Vehicle.html',{'category':category})

def Save_Vehicle(request):
    if request.method == "POST":
        v_name = request.POST.get('vname')
        v_cat = request.POST.get('cname')
        v_com = request.POST.get('coname')
        v_clr = request.POST.get('vcolor')
        v_model = request.POST.get('vmodel')
        v_img = request.FILES['vimage']
        v_des = request.POST.get('description')
        v_price = request.POST.get('price')
        obj = VehicleDB(Name= v_name, CategoryName=v_cat, Company=v_com, Color=v_clr, Model=v_model, Description=v_des, Image=v_img, Price=v_price)
        obj.save()
        return redirect(Add_Vehicle)

def Display_Vehicle(request):
    data = VehicleDB.objects.all()
    return render(request,'Display_Vehicle.html',{'data':data})

def Edit_Vehicle(request,v_id):
    category = CategoryDB.objects.all()
    vehicle = VehicleDB.objects.get(id=v_id)
    return render(request,'Edit_Vehicle.html',{'vehicle':vehicle,'category':category})

def Update_Vehicle(request,v_id):
    if request.method == "POST":
        v_name = request.POST.get('vname')
        v_cat = request.POST.get('cname')
        v_com = request.POST.get('coname')
        v_clr = request.POST.get('vcolor')
        v_model = request.POST.get('vmodel')
        v_des = request.POST.get('description')
        v_price = request.POST.get('price')
        try:
            v_img = request.FILES['vimage']
            fs = FileSystemStorage()
            file = fs.save(v_img.name,v_img)
        except MultiValueDictKeyError:
            file = VehicleDB.objects.get(id=v_id).Image
        VehicleDB.objects.filter(id=v_id).update(Name= v_name, CategoryName=v_cat, Company=v_com, Color=v_clr, Model=v_model, Description=v_des, Image=file, Price=v_price)
        return redirect(Display_Vehicle)

def Delete_Vehicle(request,v_id):
    x = VehicleDB.objects.get(id=v_id)
    x.delete()
    return redirect(Display_Vehicle)

def Contact_Details(request):
    contact = ContactDB.objects.all()
    return render(request,'Display_Contact.html',{'contact':contact})

def Contact_del(request,con_id):
    y = ContactDB.objects.get(id=con_id)
    y.delete()
    return redirect(Contact_Details)

def Booking_Data(reqest):
    book = BookingDB.objects.all()
    return render(reqest,'Booking_Data.html',{'book':book})

def Cancel_Booking(request,b_id):
    x = BookingDB.objects.get(id=b_id)
    x.delete()
    return redirect(Booking_Data)

