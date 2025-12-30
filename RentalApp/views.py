from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse
from AdminApp.models import VehicleDB
from RentalApp.models import BookingDB,RegDB,RentCartDB,OrederDB,ContactDB
from django.contrib import messages
import razorpay



# Create your views here.
def Home(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request,'Home_page.html',{'vehicles':vehicles,'count':count})

def About(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request,'About.html',{'vehicles':vehicles,'count':count})

def Services(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request,'Services.html',{'vehicles':vehicles,'count':count})

def Pricing(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request, 'Pricing.html',{'vehicles':vehicles,'count':count})

def Blog(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request, 'Blog.html',{'vehicles':vehicles,'count':count})

def Contact(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request, 'contacts.html',{'vehicles':vehicles,'count':count})

def Contact_Save(request):
    if request.method == "POST":
        nam = request.POST.get('name')
        ema = request.POST.get('email')
        sub = request.POST.get('subject')
        mes = request.POST.get('message')
        obj = ContactDB(Name=nam,Email=ema,Subject=sub,Message=mes)
        obj.save()
        return redirect(Contact)
def LogReg(request):
    return render(request, 'reg.html')
def User_Save(request):
    if request.method == "POST":
        nam = request.POST.get('uname')
        pas = request.POST.get('pass')
        cpass = request.POST.get('cpass')
        ema = request.POST.get('email')
        pho = request.POST.get('mobile')
        obj = RegDB(Username=nam, Password=pas,ConfirmPass=cpass,Email=ema,Mobile=pho)
        if RegDB.objects.filter(Username=nam).exists():
            messages.warning(request,"usernsme already exists...!")
            return redirect(LogReg)
        elif RegDB.objects.filter(Email=ema).exists():
            messages.warning(request,"emailid alraedy exists...!")
            return redirect(LogReg)
        obj.save()
        messages.warning(request,"Registration Successfully")
        return redirect(LogReg)

def user_login(request):
    if request.method == "POST":
        un = request.POST.get('uname')
        pswd = request.POST.get('pass')
        if RegDB.objects.filter(Username=un,Password=pswd).exists():
            request.session['Username'] = un
            request.session['Password'] = pswd
            messages.success(request, "Welcome to VehicleRentWorld...!")
            return redirect(Home)
        else:
            messages.warning(request, "Invalid username or password...!")
            return redirect(LogReg)
    else:
        messages.warning(request, "Invalid username...!")
        return redirect(LogReg)

def user_logout(request):
    del request.session['Username']
    del request.session['Password']
    messages.success(request, "Logout Successfully...!")
    return redirect(LogReg)
def Cars(request):
    vehicles = VehicleDB.objects.all()
    pro = RentCartDB.objects.filter(Username=request.session['Username'])
    count = pro.count()
    return render(request,'Cars.html',{'vehicles':vehicles,'count':count})

def Single_Car(request,c_id):
    vehicles = VehicleDB.objects.all()
    car = VehicleDB.objects.get(id=c_id)
    return render(request,'Single_Car.html',{'car':car, 'vehicles':vehicles})

def Book_Car(request,c_id):
    car = VehicleDB.objects.get(id=c_id)
    return render(request,'Book_Car.html',{'car':car})

def Save_Book(request):
    if request.method == "POST":
        nam = request.POST.get('name')
        ema = request.POST.get('email')
        mob = request.POST.get('mobile')
        add = request.POST.get('address')
        c_nam = request.POST.get('c_name')
        c_col = request.POST.get('c_color')
        c_mod = request.POST.get('c_model')
        c_com = request.POST.get('c_company')
        picl = request.POST.get('pickuploc')
        dropl = request.POST.get('dropoffloc')
        picd = request.POST.get('pickupd')
        dropd = request.POST.get('dropoffd')
        ramt = request.POST.get('rentamt')
        num_d = request.POST.get('numdays')
        obj = BookingDB(Name=nam, Email=ema, Mobile=mob, Address=add, C_Name=c_nam, C_Color=c_col, C_Model=c_mod, C_Company=c_com, Pick_Up_Loc=picl, Drop_Off_Loc=dropl, Pick_Up_Date=picd, Drop_Off_Date=dropd, Days=num_d, Rent_Amt=ramt)
        obj.save()
        return redirect(reverse('Bill_Page', kwargs={'b_id': obj.id}))
    return render(request, 'Bill_page.html')

def Bill_Page(request,b_id):
    book = get_object_or_404(BookingDB, id=b_id)
    messages.success(request, "Booking Successfully...!")
    return render(request,'Bill_Page.html',{'book':book})
def Book_Details(reqest):
    book = BookingDB.objects.all()
    return render(reqest,'Book_Details.html',{'book':book})

def Book_Edit(request,b_id):
    data = BookingDB.objects.get(id=b_id)
    return render(request,'Edit_Book.html',{'data':data})

def Save_Edit(request,b_id):
    if request.method == "POST":
        nam = request.POST.get('name')
        ema = request.POST.get('email')
        mob = request.POST.get('mobile')
        add = request.POST.get('address')
        c_nam = request.POST.get('c_name')
        c_col = request.POST.get('c_color')
        c_mod = request.POST.get('c_model')
        c_com = request.POST.get('c_company')
        picl = request.POST.get('pickuploc')
        dropl = request.POST.get('dropoffloc')
        picd = request.POST.get('pickupd')
        dropd = request.POST.get('dropoffd')
        ramt = request.POST.get('rentamt')
        num_d = request.POST.get('numdays')
        BookingDB.objects.filter(id=b_id).update(Name=nam, Email=ema, Mobile=mob, Address=add, C_Name=c_nam, C_Color=c_col, C_Model=c_mod, C_Company=c_com, Pick_Up_Loc=picl, Drop_Off_Loc=dropl, Pick_Up_Date=picd, Drop_Off_Date=dropd, Days=num_d, Rent_Amt=ramt)
        return redirect(Book_Details)

def Cancel_Book(request,b_id):
    x = BookingDB.objects.get(id=b_id)
    x.delete()
    return redirect(Book_Details)

def Rent_cart(request):
    if request.method == "POST":
        usname = request.POST.get('uname')
        crname = request.POST.get('cname')
        day = request.POST.get('days')
        ren = request.POST.get('rent')
        tot = request.POST.get('total')
        obj = RentCartDB(Username=usname, Car_Name=crname, Days=day, Rent=ren, TotalRent=tot)
        obj.save()
        messages.success(request, "Success...!")
        return redirect(Home)


def display_Cart(request):
    data = RentCartDB.objects.all()
    cart = RentCartDB.objects.filter(Username=request.session['Username'])
    return render(request,'Cart_Details.html',{'data':data, 'cart':cart})

def del_cart(request,c_id):
    x = RentCartDB.objects.get(id=c_id)
    x.delete()
    messages.error(request, "category deleted successfully...!")
    return redirect(display_Cart)

def Order_Page(request):
    data = RentCartDB.objects.all()
    order = RentCartDB.objects.filter(Username=request.session['Username'])
    return render(request,'Order_Page.html',{'order':order,'data':data})

def Save_Order(request):
    if request.method == "POST":
        cust_name = request.POST.get('name')
        cust_email = request.POST.get('email')
        cust_mob = request.POST.get('mobile')
        cust_addr = request.POST.get('address')
        cust_place = request.POST.get('place')
        cust_state = request.POST.get('state')
        cust_message = request.POST.get('message')
        rent_total = request.POST.get('total')
        obj = OrederDB(name=cust_name, email=cust_email, mobile=cust_mob, address=cust_addr, place=cust_place, state=cust_state, Message=cust_message, TotalRent=rent_total)
        obj.save()
        return redirect(Payment)


def Payment(request):
    #Retrieve the data from OrderDB with specified ID
    customer = OrederDB.objects.order_by('-id').first()

    #Get the amount of the specified customer
    payy = customer.TotalRent

    #convert the th amount into paisa(smallest currency unit)
    amount = int(payy*100)     #Assuming the payment amount in rupees

    #amount convert in string
    payy_str = str(amount)

    if request.method == "POST":
        order_currency = 'INR'
        client = razorpay.Client(auth=('rzp_test_FjUNQh3q5dhAgz','tAopR1RvBW56UM7yAqQhNxCd'))
        payment = client.order.create({'amount':amount,'currency':order_currency})
    return render(request,'payment.html',{'customer':customer,'payy_str':payy_str})



