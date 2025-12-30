from django.db import models

# Create your models here.
class CategoryDB(models.Model):
    CategoryName = models.CharField(max_length=50,null=True,blank=True)
    Description = models.CharField(max_length=50,null=True,blank=True)
    Image = models.ImageField(upload_to='c_image',null=True,blank=True)

class VehicleDB(models.Model):
    Name = models.CharField(max_length=50,null=True,blank=True)
    CategoryName = models.CharField(max_length=50,null=True,blank=True)
    Company = models.CharField(max_length=50,null=True,blank=True)
    Color = models.CharField(max_length=50, null=True, blank=True)
    Model = models.IntegerField(null=True, blank=True)
    Image = models.ImageField(upload_to='v_image', null=True, blank=True)
    Description = models.CharField(max_length=100,null=True,blank=True)
    Price = models.IntegerField(null=True,blank=True)