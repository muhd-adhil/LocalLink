from django import forms
from .models import Service, SubService, Booking, Review


class LoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-input', 'placeholder': 'you@example.com', 'id': 'loginEmail'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-input', 'placeholder': 'Enter your password', 'id': 'loginPassword'
    }))


class SignupForm(forms.Form):
    ROLE_CHOICES = [('customer', 'Homeowner'), ('pro', 'Professional')]

    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={
        'class': 'form-input', 'placeholder': 'John Doe', 'id': 'signupName'
    }))
    role = forms.ChoiceField(choices=ROLE_CHOICES, initial='customer')
    category = forms.ModelChoiceField(
        queryset=Service.objects.all(), required=False,
        empty_label='Select your expertise',
        widget=forms.Select(attrs={'class': 'form-input', 'id': 'signupCategory'})
    )
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-input', 'placeholder': 'you@example.com', 'id': 'signupEmail'
    }))
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-input', 'placeholder': '+91 9876543210', 'id': 'signupPhone'
    }))
    password = forms.CharField(min_length=6, widget=forms.PasswordInput(attrs={
        'class': 'form-input', 'placeholder': 'Min. 6 characters', 'id': 'signupPassword'
    }))
    password_confirm = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-input', 'placeholder': 'Re-enter password', 'id': 'signupConfirm'
    }))

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password') != cleaned.get('password_confirm'):
            raise forms.ValidationError('Passwords do not match.')
        if cleaned.get('role') == 'pro' and not cleaned.get('category'):
            raise forms.ValidationError('Please select your service category.')
        return cleaned


class BookingForm(forms.Form):
    service = forms.ModelChoiceField(
        queryset=Service.objects.all(),
        empty_label='Select a service',
        widget=forms.Select(attrs={'class': 'form-input', 'id': 'bookService'})
    )
    sub_service = forms.ModelChoiceField(
        queryset=SubService.objects.all(),
        empty_label='Select a sub-service',
        widget=forms.Select(attrs={'class': 'form-input', 'id': 'bookSubService'})
    )
    date = forms.DateField(widget=forms.DateInput(attrs={
        'class': 'form-input', 'type': 'date', 'id': 'bookDate'
    }))
    time = forms.ChoiceField(choices=[
        ('', 'Select time'),
        ('08:00 AM', '08:00 AM'), ('09:00 AM', '09:00 AM'),
        ('10:00 AM', '10:00 AM'), ('11:00 AM', '11:00 AM'),
        ('12:00 PM', '12:00 PM'), ('01:00 PM', '01:00 PM'),
        ('02:00 PM', '02:00 PM'), ('03:00 PM', '03:00 PM'),
        ('04:00 PM', '04:00 PM'), ('05:00 PM', '05:00 PM'),
        ('06:00 PM', '06:00 PM'),
    ], widget=forms.Select(attrs={'class': 'form-input', 'id': 'bookTime'}))
    address = forms.CharField(widget=forms.Textarea(attrs={
        'class': 'form-input', 'placeholder': 'Enter your full address',
        'rows': 3, 'id': 'bookAddress'
    }))
    notes = forms.CharField(required=False, widget=forms.Textarea(attrs={
        'class': 'form-input', 'placeholder': 'Any specific instructions...',
        'rows': 2, 'id': 'bookNotes'
    }))


class ReviewForm(forms.Form):
    service = forms.ModelChoiceField(
        queryset=Service.objects.all(),
        empty_label='Select a service',
        widget=forms.Select(attrs={'class': 'form-input', 'id': 'reviewService'})
    )
    rating = forms.IntegerField(min_value=1, max_value=5, widget=forms.HiddenInput(attrs={
        'id': 'ratingInput'
    }))
    title = forms.CharField(max_length=200, widget=forms.TextInput(attrs={
        'class': 'form-input', 'placeholder': 'Summarize your experience', 'id': 'reviewTitle'
    }))
    text = forms.CharField(widget=forms.Textarea(attrs={
        'class': 'form-input', 'placeholder': 'Tell us about your experience...',
        'rows': 4, 'id': 'reviewText'
    }))
