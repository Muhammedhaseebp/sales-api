from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
class Sale(models.Model):
    PAYMENT_CHOICES = ('cash','Cash'),('gpay','GPay'),('card','Card')
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    payment_method = models.CharField(max_length=10,choices=PAYMENT_CHOICES)
    date = models.DateField(auto_now_add=True)