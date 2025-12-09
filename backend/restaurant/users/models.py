from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin/Manager'),
        ('cook', 'Cook'),
        ('cashier', 'Cashier'),
        ('customer', 'Customer'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='customer')
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
class Meal(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('cooking', 'Cooking'),
        ('ready', 'Ready'),
        ('paid', 'Paid'),
    )

    customer_name = models.CharField(max_length=100)

    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    special_requests = models.TextField(blank=True, null=True, help_text="e.g. No onions, extra spicy")

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    estimated_time = models.IntegerField(help_text="Minutes to prepare", null=True, blank=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"