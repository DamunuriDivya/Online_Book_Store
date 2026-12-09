from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal


# Book Model

class Book(models.Model):

    title = models.CharField(max_length=200)

    author = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    price = models.DecimalField(max_digits=8, decimal_places=2)

    discount_percentage = models.PositiveIntegerField(default=0)

    description = models.TextField()

    stock = models.IntegerField(default=0)

    # Calculate Offer Price

    @property
    def offer_price(self):

        discount = Decimal(self.discount_percentage) / Decimal('100')

        return self.price - (self.price * discount)

    # Calculate Discount Amount

    @property
    def discount_amount(self):

        discount = Decimal(self.discount_percentage) / Decimal('100')

        return self.price * discount

    def __str__(self):
        return self.title


# Wishlist Model

class Wishlist(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username + " - " + self.book.title


# Order Model

class Order(models.Model):

    PAYMENT_CHOICES = [
        ('UPI', 'UPI Payment'),
        ('Card', 'Debit / Credit Card'),
        ('COD', 'Cash On Delivery'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    address = models.TextField()

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    order_date = models.DateTimeField(auto_now_add=True)

    payment_status = models.CharField(
        max_length=30,
        default='Pending'
    )

    def __str__(self):
        return "Order #" + str(self.id)


# Order Item Model

class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):
        return self.book.title


# Contact Message Model

class ContactMessage(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=200)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name