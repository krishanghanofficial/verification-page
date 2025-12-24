import random
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.contrib import messages
from django.core.exceptions import ObjectDoesNotExist
from .models import EmailVerification


# =========================
# SIGNUP
# =========================
def signup(request):
    if request.method == "POST":
        name = request.POST.get('name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=name,
            is_active=False
        )

        code = str(random.randint(100000, 999999))
        EmailVerification.objects.create(user=user, code=code)

        send_verification_email(user.email, code)
        messages.success(request, "Verification code sent to your email")

        return redirect('verify')

    return render(request, 'signup.html')


# =========================
# EMAIL VERIFICATION
# =========================
def verify(request):
    if request.method == "POST":
        username = request.POST.get('username')
        code = request.POST.get('code')

        try:
            user = User.objects.get(username=username)
            verification = EmailVerification.objects.get(user=user)

            if verification.is_expired():
                messages.error(request, "Code expired. Please resend.")
                return redirect('verify')

            if verification.code == code:
                verification.verified = True
                user.is_active = True
                verification.save()
                user.save()
                messages.success(request, "Email verified successfully")
                return redirect('signin')
            else:
                messages.error(request, "Invalid verification code")

        except ObjectDoesNotExist:
            messages.error(request, "Invalid username")

    return render(request, 'verify.html')


# =========================
# RESEND VERIFICATION CODE
# =========================
def resend_code(request):
    if request.method == "POST":
        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)
            verification, _ = EmailVerification.objects.get_or_create(user=user)

            new_code = str(random.randint(100000, 999999))
            verification.code = new_code
            verification.save()

            send_verification_email(user.email, new_code)
            messages.success(request, "New verification code sent")

        except ObjectDoesNotExist:
            messages.error(request, "Email not registered")

    return redirect('verify')


# =========================
# SIGN IN
# =========================
def signin(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            if not user.is_active:
                messages.error(request, "Please verify your email first")
                return redirect('signin')

            login(request, user)
            return redirect('home')

        messages.error(request, "Incorrect username or password")

    return render(request, 'signin.html')


# =========================
# LOGOUT
# =========================
def signout(request):
    logout(request)
    return redirect('signup')


# =========================
# PASSWORD RESET REQUEST
# =========================
def password_reset_request(request):
    if request.method == "POST":
        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)
            verification, _ = EmailVerification.objects.get_or_create(user=user)

            code = str(random.randint(100000, 999999))
            verification.code = code
            verification.save()

            send_password_reset_email(user.email, code)
            messages.success(request, "Password reset code sent")

            return redirect('passwordresetconfirm')

        except ObjectDoesNotExist:
            messages.error(request, "Email not registered")

    return render(request, 'passwordreset.html')


# =========================
# PASSWORD RESET CONFIRM
# =========================
def password_reset_confirm(request):
    if request.method == "POST":
        username = request.POST.get('username')
        code = request.POST.get('code')
        new_password = request.POST.get('password')

        try:
            user = User.objects.get(username=username)
            verification = EmailVerification.objects.get(user=user)

            if verification.is_expired():
                messages.error(request, "Reset code expired")
                return redirect('passwordreset')

            if verification.code == code:
                user.set_password(new_password)
                user.save()
                messages.success(request, "Password reset successful")
                return redirect('signin')
            else:
                messages.error(request, "Invalid reset code")

        except ObjectDoesNotExist:
            messages.error(request, "Invalid user")

    return render(request, 'passwordresetconfirm.html')


# =========================
# HOME (PROTECTED)
# =========================
@login_required(login_url='signin')
def home(request):
    return render(request, 'home.html')


# =========================
# EMAIL HELPERS
# =========================
def send_verification_email(email, code):
    html = render_to_string(
        'email_verification.html',
        {'code': code}
    )
    msg = EmailMultiAlternatives(
        subject="Verify Your Email",
        body=strip_tags(html),
        from_email="noreply@gmail.com",
        to=[email]
    )
    msg.attach_alternative(html, "text/html")
    msg.send()


def send_password_reset_email(email, code):
    html = render_to_string(
        'email_password_reset.html',
        {'code': code}
    )
    msg = EmailMultiAlternatives(
        subject="Password Reset Code",
        body=strip_tags(html),
        from_email="noreply@gmail.com",
        to=[email]
    )
    msg.attach_alternative(html, "text/html")
    msg.send()
