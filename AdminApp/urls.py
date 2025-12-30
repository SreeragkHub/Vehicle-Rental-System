from django.urls import path
from AdminApp import views

urlpatterns = [
    path('index/',views.index,name="index"),
    path('admin_log_page/',views.admin_log_page,name="admin_log_page"),
    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),
    path('Add_Category/',views.Add_Category,name="Add_Category"),
    path('Add_Vehicle/',views.Add_Vehicle,name="Add_Vehicle"),
    path('Save_Category/',views.Save_Category,name="Save_Category"),
    path('Display_Category/',views.Display_Category,name="Display_Category"),
    path('Category_Edit/<int:c_id>', views.Category_Edit, name="Category_Edit"),
    path('Update_Category/<int:c_id>', views.Update_Category, name="Update_Category"),
    path('Delete_Category/<int:c_id>',views.Delete_Category,name="Delete_Category"),
    path('Save_Vehicle/',views.Save_Vehicle,name="Save_Vehicle"),
    path('Display_Vehicle/',views.Display_Vehicle,name="Display_Vehicle"),
    path('Edit_Vehicle/<int:v_id>',views.Edit_Vehicle,name="Edit_Vehicle"),
    path('Update_Vehicle/<int:v_id>', views.Update_Vehicle, name="Update_Vehicle"),
    path('Delete_Vehicle/<int:v_id>',views.Delete_Vehicle,name="Delete_Vehicle"),
    path('Contact_Details/',views.Contact_Details,name="Contact_Details"),
    path('Contact_del/<int:con_id>',views.Contact_del,name="Contact_del"),
    path('Booking_Data/',views.Booking_Data,name="Booking_Data"),
    path("Cancel_Booking/<int:b_id>",views.Cancel_Booking,name="Cancel_Booking")
]