from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Book, Wishlist, Order, OrderItem, ContactMessage


def home(request):
    return render(request, 'books/home.html')


def book_list(request):

    query = request.GET.get('q')

    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    return render(request, 'books/book_list.html', {'books': books})


def book_detail(request, id):

    book = get_object_or_404(Book, id=id)

    return render(request, 'books/book_detail.html', {'book': book})


def add_to_cart(request, id):

    book = get_object_or_404(Book, id=id)

    cart = request.session.get('cart', {})

    book_id = str(book.id)

    if book_id in cart:
        cart[book_id] += 1
    else:
        cart[book_id] = 1

    request.session['cart'] = cart

    return redirect('cart')


# Cart Page with Discount

def cart(request):

    cart_items = request.session.get('cart', {})

    books = []
    total = 0

    for book_id, quantity in cart_items.items():

        book = get_object_or_404(Book, id=book_id)

        subtotal = book.offer_price * quantity

        total += subtotal

        books.append({
            'book': book,
            'quantity': quantity,
            'subtotal': subtotal,
            'original_price': book.price,
            'offer_price': book.offer_price,
            'discount_amount': book.discount_amount
        })

    return render(request, 'books/cart.html', {
        'books': books,
        'total': total
    })


def remove_from_cart(request, id):

    cart = request.session.get('cart', {})

    book_id = str(id)

    if book_id in cart:
        del cart[book_id]

    request.session['cart'] = cart

    return redirect('cart')


def register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'books/register.html', {
                'error': 'Username already exists!'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'books/register.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            return render(request, 'books/login.html', {
                'error': 'Invalid Username or Password!'
            })

    return render(request, 'books/login.html')


def user_logout(request):

    logout(request)

    return redirect('home')


def add_to_wishlist(request, id):

    if not request.user.is_authenticated:
        return redirect('login')

    book = get_object_or_404(Book, id=id)

    Wishlist.objects.get_or_create(
        user=request.user,
        book=book
    )

    return redirect('wishlist')


def wishlist(request):

    if not request.user.is_authenticated:
        return redirect('login')

    items = Wishlist.objects.filter(user=request.user)

    return render(request, 'books/wishlist.html', {
        'items': items
    })


# Payment Page with Discount

def payment(request):

    cart_items = request.session.get('cart', {})

    if not cart_items:
        return redirect('cart')

    books = []
    total = 0

    for book_id, quantity in cart_items.items():

        book = get_object_or_404(Book, id=book_id)

        subtotal = book.offer_price * quantity

        total += subtotal

        books.append({
            'book': book,
            'quantity': quantity,
            'subtotal': subtotal,
            'original_price': book.price,
            'offer_price': book.offer_price,
            'discount_amount': book.discount_amount
        })

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        payment_method = request.POST.get('payment')

        if payment_method not in ['UPI', 'Card', 'COD']:
            return render(request, 'books/payment.html', {
                'books': books,
                'total': total,
                'error': 'Please select a valid payment method.'
            })

        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            name=name,
            email=email,
            phone=phone,
            address=address,
            payment_method=payment_method,
            total_amount=total,
            payment_status='Pending'
        )

        for item in books:

            OrderItem.objects.create(
                order=order,
                book=item['book'],
                quantity=item['quantity'],
                price=item['offer_price']
            )

        request.session['cart'] = {}

        return redirect('order_success', order_id=order.id)

    return render(request, 'books/payment.html', {
        'books': books,
        'total': total
    })


def order_success(request, order_id):

    order = get_object_or_404(Order, id=order_id)

    return render(request, 'books/order_success.html', {
        'order': order
    })


# About Us Page

def about(request):

    return render(request, 'books/about.html')


# Contact Us Page

def contact(request):

    success = ''

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        success = 'Your message has been sent successfully!'

    return render(request, 'books/contact.html', {
        'success': success
    })


# User Profile Page

def profile(request):

    if not request.user.is_authenticated:
        return redirect('login')

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-order_date')

    wishlist_items = Wishlist.objects.filter(
        user=request.user
    )

    return render(request, 'books/profile.html', {
        'orders': orders,
        'wishlist_items': wishlist_items
    })