from django.shortcuts import render, redirect
from django.contrib import messages
import string, random
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

def home(request):
    return render(request, 'core/home.html')

def therapy(request):
    return render(request, 'core/therapy.html')

def about(request):
    return render(request, 'core/about.html')

def meditation(request):
    return render(request, 'core/meditation.html')

def contact(request):
    return render(request, 'core/contact.html')

def trials_view(request):
    return render(request, 'core/trials.html')

def family_therapy(request):
    return render(request, 'core/family.html')

def approach_form(request):
    if request.method == 'POST':
        # Collect form fields
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        mobile_no = request.POST.get('mobile_no')
        email = request.POST.get('email')
        therapy_days = request.POST.get('therapy_days')
        family_members_count = request.POST.get('family_members_count')
        address = request.POST.get('address')
        time_availability = request.POST.get('time_availability')
        current_city = request.POST.get('current_city')

        # Generate transaction id
        transaction_id = generate_transaction_id()

        # Store in session
        request.session['transaction_id'] = transaction_id
        request.session['user_data'] = {
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
            'mobile_no': mobile_no,
            'therapy_days': therapy_days,
            'family_members_count': family_members_count,
            'address': address,
            'time_availability': time_availability,
            'current_city': current_city,
        }

        # Instead of redirecting → show popup in approach.html
        return render(request, 'core/approach.html', {
            'show_popup': True
        })

    return render(request, 'core/approach.html')


def payment_page(request):
    return render(request, 'core/payment.html')


def generate_transaction_id():
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(25))

# Registration view
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if not username or not email or not password or not password2:
            messages.error(request, "All fields are required.")
        elif password != password2:
            messages.error(request, "Passwords do not match.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            messages.success(request, "Registration successful. You can now login.")
            return redirect('login')
    return render(request, 'core/register.html')


# Login view
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # Logs in the user and starts session
            messages.success(request, f"Welcome, {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'core/login.html')


# Logout view
def logout_view(request):
    logout(request)  # Ends the session
    messages.success(request, "You have been logged out.")
    return redirect('login')