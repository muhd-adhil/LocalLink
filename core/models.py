import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    ROLE_CHOICES = [
        ('customer', 'Homeowner'),
        ('pro', 'Professional'),
    ]

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='customer')
    phone = models.CharField(max_length=20, blank=True)
    is_email_verified = models.BooleanField(default=False)
    category = models.ForeignKey(
        'Service', on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='professionals',
        help_text='Only for Pro users: their service expertise'
    )

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_pro(self):
        return self.role == 'pro'

    @property
    def is_customer(self):
        return self.role == 'customer'



class Service(models.Model):
    slug = models.SlugField(unique=True, help_text='URL identifier, e.g. plumbing')
    title = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, help_text='Emoji icon')
    color = models.CharField(max_length=10, help_text='Hex color e.g. #3b82f6')
    color_light = models.CharField(max_length=10, help_text='Light variant e.g. #dbeafe')
    tagline = models.CharField(max_length=200)
    description = models.TextField()
    image = models.URLField(blank=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0.0)
    review_count = models.IntegerField(default=0)
    pro_count = models.IntegerField(default=0)
    starting_price = models.IntegerField(default=0)
    price_unit = models.CharField(max_length=20, default='visit')

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f"{self.icon} {self.title}"

    @property
    def color_class(self):
        """Maps hex color to CSS class suffix for service cards."""
        color_map = {
            '#3b82f6': 'blue', '#eab308': 'yellow', '#10b981': 'green',
            '#8b5cf6': 'purple', '#f97316': 'orange', '#ef4444': 'red',
            '#14b8a6': 'teal', '#22c55e': 'green',
        }
        return color_map.get(self.color, 'blue')


class ServiceFeature(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='features')
    text = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.text


class SubService(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='sub_services')
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    duration = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} — ₹{self.price}"



class Booking(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('assigned', 'Pro Assigned'),
        ('on-the-way', 'On the Way'),
        ('in-progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    TRACKING_STAGES = [
        {'stage': 'confirmed',   'label': 'Booking Confirmed', 'icon': '✓'},
        {'stage': 'assigned',    'label': 'Pro Assigned',      'icon': '👤'},
        {'stage': 'on-the-way',  'label': 'On the Way',        'icon': '🚗'},
        {'stage': 'in-progress', 'label': 'In Progress',       'icon': '🔧'},
        {'stage': 'completed',   'label': 'Completed',         'icon': '🏆'},
    ]

    booking_id = models.CharField(max_length=20, unique=True, editable=False)
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    assigned_pro = models.ForeignKey(
        User, on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='assigned_jobs'
    )
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    sub_service = models.ForeignKey(SubService, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.CharField(max_length=20)
    address = models.TextField()
    notes = models.TextField(blank=True)
    price = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    created_at = models.DateTimeField(auto_now_add=True)
    confirmed_at = models.DateTimeField(auto_now_add=True)
    assigned_at = models.DateTimeField(null=True, blank=True)
    on_the_way_at = models.DateTimeField(null=True, blank=True)
    in_progress_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.booking_id} — {self.service.title}"

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = 'BK' + uuid.uuid4().hex[:8].upper()
        super().save(*args, **kwargs)

    def get_tracking_stages(self):
        """Return tracking stages with completion status for the order tracker."""
        from django.utils import timezone

        stage_order = [s['stage'] for s in self.TRACKING_STAGES]
        current_idx = stage_order.index(self.status) if self.status in stage_order else -1

        timestamp_fields = {
            'confirmed': self.confirmed_at,
            'assigned': self.assigned_at,
            'on-the-way': self.on_the_way_at,
            'in-progress': self.in_progress_at,
            'completed': self.completed_at,
        }

        stages = []
        for i, stage_info in enumerate(self.TRACKING_STAGES):
            completed = i <= current_idx
            ts = timestamp_fields.get(stage_info['stage'])
            is_active = (i == current_idx + 1) if current_idx < len(self.TRACKING_STAGES) - 1 else False

            stages.append({
                'stage': stage_info['stage'],
                'label': stage_info['label'],
                'icon': stage_info['icon'],
                'completed': completed,
                'is_active': is_active,
                'timestamp': ts.strftime('%d %b %I:%M %p') if ts else '',
            })
        return stages

    @property
    def progress_percent(self):
        stage_order = [s['stage'] for s in self.TRACKING_STAGES]
        if self.status not in stage_order:
            return 0
        idx = stage_order.index(self.status)
        total = len(stage_order) - 1
        return int((idx / total) * 100) if total else 0

    def get_status_display_custom(self):
        return dict(self.STATUS_CHOICES).get(self.status, self.status)

    def advance_status(self, new_status, pro_user=None):
        """Advance booking to a new status, setting timestamps."""
        from django.utils import timezone
        now = timezone.now()

        timestamp_map = {
            'assigned': 'assigned_at',
            'on-the-way': 'on_the_way_at',
            'in-progress': 'in_progress_at',
            'completed': 'completed_at',
        }

        self.status = new_status
        if new_status in timestamp_map:
            setattr(self, timestamp_map[new_status], now)

        if new_status == 'assigned' and pro_user:
            self.assigned_pro = pro_user

        self.save()


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(1, 6)])
    title = models.CharField(max_length=200)
    text = models.TextField()
    helpful_count = models.IntegerField(default=0)
    verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{'★' * self.rating} {self.title} — {self.user.get_full_name()}"
