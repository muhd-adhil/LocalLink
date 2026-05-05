from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings

from .models import Service, SubService, Booking, Review, User
from .forms import LoginForm, SignupForm, BookingForm, ReviewForm



def home(request):
    services = Service.objects.all()
    # Testimonials — pick 3 verified reviews with highest helpful count
    testimonials = Review.objects.filter(verified=True).order_by('-helpful_count')[:3]
    return render(request, 'home.html', {
        'services': services,
        'testimonials': testimonials,
    })


def services_list(request):
    query = request.GET.get('q', '').strip()
    services = Service.objects.all()
    if query:
        services = services.filter(
            Q(title__icontains=query) | Q(tagline__icontains=query) | Q(description__icontains=query)
        )
    return render(request, 'services.html', {
        'services': services,
        'query': query,
    })


def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug)
    reviews = Review.objects.filter(service=service).select_related('user')
    return render(request, 'service_detail.html', {
        'service': service,
        'reviews': reviews,
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    tab = request.GET.get('tab', 'login')

    if request.method == 'POST':
        form_type = request.POST.get('form_type', 'login')

        if form_type == 'login':
            email = request.POST.get('email', '').strip()
            password = request.POST.get('password', '')

            # Find user by email
            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None

            if user:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                next_url = request.POST.get('next') or request.GET.get('next', '')
                if next_url:
                    return redirect(next_url)
                if user.is_pro:
                    return redirect('pro_dashboard')
                return redirect('home')
            else:
                messages.error(request, 'Invalid email or password.')
                tab = 'login'

    return render(request, 'login.html', {
        'tab': tab,
        'redirect_url': request.GET.get('next', ''),
    })


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')
        role = request.POST.get('role', 'customer')
        category_slug = request.POST.get('category', '')

        # Validation
        if not name or not email or not password:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'login.html', {'tab': 'signup'})

        if password != password_confirm:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'login.html', {'tab': 'signup'})

        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
            return render(request, 'login.html', {'tab': 'signup'})

        if User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'login.html', {'tab': 'signup'})

        if role == 'pro' and not category_slug:
            messages.error(request, 'Please select your service category.')
            return render(request, 'login.html', {'tab': 'signup'})

        # Create user
        names = name.split(' ', 1)
        first_name = names[0]
        last_name = names[1] if len(names) > 1 else ''
        username = email.split('@')[0] + '_' + str(User.objects.count())

        category = None
        if role == 'pro' and category_slug:
            category = Service.objects.filter(slug=category_slug).first()

        user = User.objects.create_user(
            username=username, email=email, password=password,
            first_name=first_name, last_name=last_name,
            phone=phone, role=role, category=category,
            is_active=False,
        )

        # Send verification email
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        verify_url = request.build_absolute_uri(f'/verify-email/{uid}/{token}/')

        send_mail(
            subject='Verify your Local Link account',
            message=f'Hi {first_name},\n\nClick the link below to verify your email:\n{verify_url}\n\nThanks,\nLocal Link Team',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=True,
        )

        messages.success(request, 'Account created! Please check your email to verify your account.')
        return render(request, 'login.html', {'tab': 'login'})

    return render(request, 'login.html', {'tab': 'signup'})


def verify_email(request, uidb64, token):
    """Verify user email from the link sent during signup."""
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (User.DoesNotExist, ValueError, TypeError):
        user = None

    if user and default_token_generator.check_token(user, token):
        user.is_active = True
        user.is_email_verified = True
        user.save()
        login(request, user)
        messages.success(request, f'Email verified! Welcome, {user.first_name}!')
        if user.is_pro:
            return redirect('pro_dashboard')
        return redirect('home')
    else:
        messages.error(request, 'Invalid or expired verification link.')
        return redirect('login')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


@login_required
def booking_view(request):
    tab = request.GET.get('tab', 'book')
    services = Service.objects.all()
    confirmation = None

    if request.method == 'POST':
        service_slug = request.POST.get('service', '')
        sub_service_id = request.POST.get('sub_service', '')
        date = request.POST.get('date', '')
        time = request.POST.get('time', '')
        address = request.POST.get('address', '').strip()
        notes = request.POST.get('notes', '').strip()

        service = Service.objects.filter(slug=service_slug).first()
        sub_service = SubService.objects.filter(id=sub_service_id).first()

        if service and sub_service and date and time and address:
            booking = Booking.objects.create(
                customer=request.user,
                service=service,
                sub_service=sub_service,
                date=date,
                time=time,
                address=address,
                notes=notes,
                price=sub_service.price,
            )
            messages.success(request, f'Booking confirmed! ID: {booking.booking_id}')
            confirmation = booking

            # Send booking confirmation email to customer
            send_mail(
                subject=f'Booking Confirmed — {booking.booking_id}',
                message=(
                    f'Hi {request.user.first_name},\n\n'
                    f'Your booking has been confirmed!\n\n'
                    f'Service: {service.title} — {sub_service.name}\n'
                    f'Date: {date}\n'
                    f'Time: {time}\n'
                    f'Address: {address}\n'
                    f'Amount: ₹{sub_service.price}\n'
                    f'Booking ID: {booking.booking_id}\n\n'
                    f'Thanks,\nLocal Link Team'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[request.user.email],
                fail_silently=True,
            )

            # Notify professionals in this service category
            pros = User.objects.filter(role='pro', category=service, is_active=True)
            pro_emails = [p.email for p in pros if p.email]
            if pro_emails:
                send_mail(
                    subject=f'New Booking Available — {service.title}',
                    message=(
                        f'A new booking is available in your category!\n\n'
                        f'Service: {service.title} — {sub_service.name}\n'
                        f'Date: {date} at {time}\n'
                        f'Location: {address}\n\n'
                        f'Log in to your Pro Dashboard to accept this job.\n\n'
                        f'— Local Link Team'
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=pro_emails,
                    fail_silently=True,
                )
        else:
            messages.error(request, 'Please fill in all required fields.')

    # Get user bookings for "My Bookings" tab
    bookings = Booking.objects.filter(customer=request.user).select_related('service', 'sub_service')

    # Pre-select service if passed via URL
    selected_service = request.GET.get('service', '')
    sub_services = []
    if selected_service:
        svc = Service.objects.filter(slug=selected_service).first()
        if svc:
            sub_services = svc.sub_services.all()

    return render(request, 'booking.html', {
        'services': services,
        'bookings': bookings,
        'confirmation': confirmation,
        'tab': tab,
        'selected_service': selected_service,
        'sub_services': sub_services,
    })



def reviews_view(request):
    services = Service.objects.all()
    selected_service = request.GET.get('service', '')

    if request.method == 'POST' and request.user.is_authenticated:
        service_slug = request.POST.get('service', '')
        rating = request.POST.get('rating', 0)
        title = request.POST.get('title', '').strip()
        text = request.POST.get('text', '').strip()

        service = Service.objects.filter(slug=service_slug).first()
        if service and rating and title and text:
            Review.objects.create(
                user=request.user,
                service=service,
                rating=int(rating),
                title=title,
                text=text,
            )
            messages.success(request, 'Review submitted successfully! Thank you for your feedback.')
            return redirect(f'/reviews/?service={service_slug}')
        else:
            messages.error(request, 'Please fill in all fields and select a rating.')

    reviews = Review.objects.select_related('user', 'service')
    if selected_service:
        reviews = reviews.filter(service__slug=selected_service)

    return render(request, 'reviews.html', {
        'services': services,
        'reviews': reviews,
        'selected_service': selected_service,
    })


@login_required
def pro_dashboard(request):
    if not request.user.is_pro:
        messages.error(request, 'Access denied. Pro accounts only.')
        return redirect('home')

    tab = request.GET.get('tab', 'new')
    category = request.user.category

    if tab == 'new':
        jobs = Booking.objects.filter(
            service=category, status='confirmed'
        ).select_related('customer', 'service', 'sub_service')
    else:
        jobs = Booking.objects.filter(
            assigned_pro=request.user,
            status__in=['assigned', 'on-the-way', 'in-progress']
        ).select_related('customer', 'service', 'sub_service')

    return render(request, 'pro_dashboard.html', {
        'jobs': jobs,
        'tab': tab,
    })


@login_required
def pro_update_status(request):
    if request.method != 'POST' or not request.user.is_pro:
        return redirect('pro_dashboard')

    booking_id = request.POST.get('booking_id', '')
    new_status = request.POST.get('new_status', '')

    booking = get_object_or_404(Booking, booking_id=booking_id)

    valid_transitions = {
        'confirmed': 'assigned',
        'assigned': 'on-the-way',
        'on-the-way': 'in-progress',
        'in-progress': 'completed',
    }

    expected_next = valid_transitions.get(booking.status)
    if new_status != expected_next:
        messages.error(request, 'Invalid status transition.')
        return redirect('pro_dashboard')

    booking.advance_status(new_status, pro_user=request.user)

    status_label = dict(Booking.STATUS_CHOICES).get(new_status, new_status)
    messages.success(request, f'Status updated to "{status_label}"')

    # Send completion email to customer when job is done
    if new_status == 'completed' and booking.customer.email:
        send_mail(
            subject=f'Service Completed — {booking.booking_id}',
            message=(
                f'Hi {booking.customer.first_name},\n\n'
                f'Your service has been completed!\n\n'
                f'Service: {booking.service.title} — {booking.sub_service.name}\n'
                f'Completed by: {request.user.get_full_name()}\n'
                f'Amount: ₹{booking.price}\n\n'
                f'We hope you had a great experience. '
                f'Please leave a review on our website!\n\n'
                f'Thanks,\nLocal Link Team'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[booking.customer.email],
            fail_silently=True,
        )

    # If just accepted, go to active tab; otherwise stay on active
    tab = 'active' if new_status != 'completed' else 'new'
    return redirect(f'/pro/dashboard/?tab={tab}')


@login_required
def cancel_booking(request, booking_id):
    """Cancel a booking (CRUD Delete operation)."""
    booking = get_object_or_404(Booking, booking_id=booking_id, customer=request.user)

    if booking.status in ['confirmed', 'assigned']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, f'Booking {booking_id} has been cancelled.')
    else:
        messages.error(request, 'This booking cannot be cancelled at this stage.')

    return redirect('/booking/?tab=my-bookings')


def api_sub_services(request, service_slug):
    service = get_object_or_404(Service, slug=service_slug)
    subs = service.sub_services.all().values('id', 'name', 'price', 'duration')
    return JsonResponse(list(subs), safe=False)
