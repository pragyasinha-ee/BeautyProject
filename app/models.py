from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()

    def __str__(self):
        return self.name

class Booking(models.Model):
    name = models.CharField(max_length=100)
    service = models.CharField(max_length=100)
    date = models.DateField()

    def __str__(self):
        return self.name        

class Product(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='products/',null=True,blank='true')
    def __str__(self):
        return self.name        

class Branch(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    contact = models.CharField(max_length=15)

    def __str__(self):
        return self.name

class Order(models.Model):
    product_name = models.CharField(max_length=200)
    customer_name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.product_name        

class Booking(models.Model):
    name = models.CharField(max_length=100)
    service = models.CharField(max_length=200)
    date = models.DateField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name        