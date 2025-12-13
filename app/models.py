from django.db import models
from django.urls import reverse

class Brand(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)

class Order(models.Model):
    order_date = models.DateTimeField()
    total_amount = models.DecimalField(max_digits=10,decimal_places=2)
    status = models.CharField(max_length=50)
    payment_method = models.CharField(max_length=50)
    shipping_address_snapshot = models.TextField()

class Review(models.Model):
    comment = models.TextField(max_length=50)
    review_date = models.DateTimeField()
    color = models.CharField(max_length=50)
    is_approved = models.BooleanField()

class Customer(models.Model):
    title = models.CharField(max_length=50)
    user = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    body = models.TextField()
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=11)
    shipping_address = models.TextField()
    billing_address = models.TextField()
    brand = models.ManyToManyField(Brand)
    order = models.ForeignKey("Order", on_delete=models.CASCADE , null=True,
        blank=True)
    review = models.ForeignKey("Review", on_delete=models.CASCADE , null=True,
        blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("customer_detail", kwargs={"pk": self.pk})

class Product(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stock_quantity = models.IntegerField()
    body_type = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    brand = models.ForeignKey("Brand", on_delete=models.CASCADE)