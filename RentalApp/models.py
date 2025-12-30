from django.db import models

# Create your models here.
class BookingDB(models.Model):
    Name = models.CharField(max_length=100,null=True,blank=True)
    Email = models.CharField(max_length=100, null=True, blank=True)
    Mobile = models.CharField(max_length=100, null=True, blank=True)
    Address = models.CharField(max_length=100, null=True, blank=True)
    C_Name = models.CharField(max_length=100, null=True, blank=True)
    C_Color = models.CharField(max_length=100, null=True, blank=True)
    C_Model = models.CharField(max_length=100, null=True, blank=True)
    C_Company = models.CharField(max_length=100, null=True, blank=True)
    Pick_Up_Loc = models.CharField(max_length=100, null=True, blank=True)
    Drop_Off_Loc = models.CharField(max_length=100, null=True, blank=True)
    Pick_Up_Date = models.CharField(max_length=100, null=True, blank=True)
    Drop_Off_Date = models.CharField(max_length=100, null=True, blank=True)
    Days = models.CharField(max_length=100, null=True, blank=True)
    Rent_Amt = models.CharField(max_length=100, null=True, blank=True)

class RegDB(models.Model):
    Username = models.CharField(max_length=50,null=True,blank=True)
    Password = models.CharField(max_length=50,null=True,blank=True)
    ConfirmPass = models.CharField(max_length=50,null=True,blank=True)
    Mobile = models.IntegerField(null=True,blank=True)
    Email = models.EmailField(max_length=50,null=True,blank=True)

class RentCartDB(models.Model):
    Username = models.CharField(max_length=50, null=True, blank=True)
    Car_Name = models.CharField(max_length=50, null=True, blank=True)
    Days = models.IntegerField(null=True,blank=True)
    Rent = models.IntegerField(null=True,blank=True)
    TotalRent = models.IntegerField(null=True,blank=True)

class OrederDB(models.Model):
    name = models.CharField(max_length=50, null=True, blank=True)
    email = models.CharField(max_length=50, null=True, blank=True)
    mobile = models.CharField(max_length=50, null=True, blank=True)
    address = models.CharField(max_length=50, null=True, blank=True)
    place = models.CharField(max_length=50, null=True, blank=True)
    state = models.CharField(max_length=50, null=True, blank=True)
    Message = models.CharField(max_length=50, null=True, blank=True)
    TotalRent = models.IntegerField(null=True, blank=True)

class ContactDB(models.Model):
    Name = models.CharField(max_length=50,null=True,blank=True)
    Email = models.EmailField(max_length=50,null=True,blank=True)
    Subject = models.CharField(max_length=50,null=True,blank=True)
    Message = models.CharField(max_length=50,null=True,blank=True)





