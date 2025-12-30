from django.urls import path
from RentalApp import views

urlpatterns=[
    path('Home/',views.Home,name="Home"),
    path('',views.LogReg,name="LogReg"),
    path('About/',views.About,name="About"),
    path('Services/',views.Services,name="Services"),
    path('Pricing/',views.Pricing,name="Pricing"),
    path('Blog/',views.Blog,name="Blog"),
    path('Contact/',views.Contact,name="Contact"),
    path('Contact_Save/',views.Contact_Save,name="Contact_Save"),
    path('User_Save/',views.User_Save,name="User_Save"),
    path('user_login/',views.user_login,name="user_login"),
    path('user_logout/',views.user_logout,name="user_logout"),
    path('Cars/',views.Cars,name="Cars"),
    path('Single_Car/<int:c_id>',views.Single_Car,name="Single_Car"),
    path('Book_Car/<int:c_id>',views.Book_Car,name="Book_Car"),
    path('Save_Book/',views.Save_Book,name="Save_Book"),
    path('Bill_Page/<int:b_id>',views.Bill_Page,name="Bill_Page"),
    path('Book_Details/',views.Book_Details,name="Book_Details"),
    path('Book_Edit/<int:b_id>',views.Book_Edit,name="Book_Edit"),
    path('Save_Edit/<int:b_id>',views.Save_Edit,name="Save_Edit"),
    path('Cancel_Book/<int:b_id>',views.Cancel_Book,name="Cancel_Book"),
    path('Rent_cart/',views.Rent_cart,name="Rent_cart"),
    path('display_Cart/',views.display_Cart,name="display_Cart"),
    path('del_cart/<int:c_id>',views.del_cart,name="del_cart"),
    path('Order_Page/',views.Order_Page,name="Order_Page"),
    path('Save_Order/',views.Save_Order,name="Save_Order"),
    path('Payment/',views.Payment,name="Payment")


]