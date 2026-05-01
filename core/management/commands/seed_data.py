"""
Seed the database with initial services, sub-services, features, and reviews.
Usage: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from core.models import Service, ServiceFeature, SubService, Review, User


SERVICES_DATA = [
    {
        'slug': 'plumbing', 'title': 'Plumbing', 'icon': '🔧',
        'color': '#3b82f6', 'color_light': '#dbeafe',
        'tagline': 'Expert plumbing solutions for every need',
        'description': 'From leaky faucets to full bathroom renovations, our verified plumbing professionals handle it all. Licensed, insured, and background-checked — your pipes are in safe hands.',
        'image': 'https://images.unsplash.com/photo-1585704032915-c3400ca199e7?w=800&q=80',
        'rating': 4.9, 'review_count': 2340, 'pro_count': 245,
        'starting_price': 299, 'price_unit': 'visit',
        'features': [
            'Emergency 24/7 service available', 'Licensed & certified professionals',
            'Free inspection with every booking', 'Upfront pricing — no hidden fees',
            '90-day workmanship warranty', 'Same-day service available'
        ],
        'sub_services': [
            {'name': 'Leak Detection & Repair', 'price': 299, 'duration': '1-2 hrs'},
            {'name': 'Pipe Installation', 'price': 799, 'duration': '2-4 hrs'},
            {'name': 'Drain Cleaning', 'price': 499, 'duration': '1-2 hrs'},
            {'name': 'Water Heater Repair', 'price': 599, 'duration': '1-3 hrs'},
            {'name': 'Bathroom Fitting', 'price': 1499, 'duration': '3-5 hrs'},
            {'name': 'Toilet Repair/Install', 'price': 399, 'duration': '1-2 hrs'},
        ]
    },
    {
        'slug': 'electrical', 'title': 'Electrical', 'icon': '⚡',
        'color': '#eab308', 'color_light': '#fefce8',
        'tagline': 'Safe and reliable electrical services',
        'description': 'Our certified electricians deliver safe, code-compliant electrical work for your home. From simple repairs to complete rewiring, trust the experts for all your electrical needs.',
        'image': 'https://images.unsplash.com/photo-1621905251189-08b45d6a269e?w=800&q=80',
        'rating': 4.8, 'review_count': 1890, 'pro_count': 198,
        'starting_price': 349, 'price_unit': 'visit',
        'features': [
            'Certified electricians only', 'Code-compliant installations',
            'Safety inspection included', 'Surge protection solutions',
            '1-year warranty on all work', 'Emergency service available'
        ],
        'sub_services': [
            {'name': 'Wiring & Rewiring', 'price': 999, 'duration': '3-6 hrs'},
            {'name': 'Switch/Socket Install', 'price': 349, 'duration': '30-60 min'},
            {'name': 'Fan Installation', 'price': 449, 'duration': '1 hr'},
            {'name': 'MCB/Fuse Box Repair', 'price': 699, 'duration': '1-2 hrs'},
            {'name': 'Lighting Installation', 'price': 399, 'duration': '1-2 hrs'},
            {'name': 'Inverter/UPS Setup', 'price': 799, 'duration': '2-3 hrs'},
        ]
    },
    {
        'slug': 'cleaning', 'title': 'Cleaning', 'icon': '🧹',
        'color': '#10b981', 'color_light': '#ecfdf5',
        'tagline': 'Spotless homes, happy families',
        'description': 'Professional cleaning services that leave your home sparkling. We use eco-friendly products and systematic cleaning methods to ensure every corner shines.',
        'image': 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=800&q=80',
        'rating': 4.9, 'review_count': 3120, 'pro_count': 312,
        'starting_price': 499, 'price_unit': 'session',
        'features': [
            'Eco-friendly cleaning products', 'Trained & uniformed staff',
            'Equipment provided', 'Customizable cleaning plans',
            'Satisfaction guaranteed', 'Regular & deep clean options'
        ],
        'sub_services': [
            {'name': 'Regular Home Cleaning', 'price': 499, 'duration': '2-3 hrs'},
            {'name': 'Deep Home Cleaning', 'price': 1499, 'duration': '4-6 hrs'},
            {'name': 'Kitchen Deep Clean', 'price': 799, 'duration': '2-3 hrs'},
            {'name': 'Bathroom Deep Clean', 'price': 599, 'duration': '1-2 hrs'},
            {'name': 'Sofa & Carpet Cleaning', 'price': 899, 'duration': '2-3 hrs'},
            {'name': 'Move-in/Move-out Clean', 'price': 2499, 'duration': '5-8 hrs'},
        ]
    },
    {
        'slug': 'painting', 'title': 'Painting', 'icon': '🎨',
        'color': '#8b5cf6', 'color_light': '#faf5ff',
        'tagline': 'Transform your space with vibrant colors',
        'description': 'Give your home a fresh new look with our professional painting services. Expert color consultation, premium paints, and flawless finishes guaranteed.',
        'image': 'https://images.unsplash.com/photo-1562259929-b4e1fd3aef09?w=800&q=80',
        'rating': 4.9, 'review_count': 1120, 'pro_count': 156,
        'starting_price': 1999, 'price_unit': 'room',
        'features': [
            'Free color consultation', 'Premium brand paints used',
            'Surface preparation included', 'Clean & tidy work area',
            '2-year paint warranty', 'Texture & design options'
        ],
        'sub_services': [
            {'name': 'Interior Wall Painting', 'price': 1999, 'duration': '1-2 days'},
            {'name': 'Exterior Painting', 'price': 3999, 'duration': '2-4 days'},
            {'name': 'Texture Painting', 'price': 2999, 'duration': '1-2 days'},
            {'name': 'Wood & Metal Painting', 'price': 999, 'duration': '3-5 hrs'},
            {'name': 'Waterproofing', 'price': 1499, 'duration': '1 day'},
            {'name': 'Full Home Painting', 'price': 8999, 'duration': '3-5 days'},
        ]
    },
    {
        'slug': 'carpentry', 'title': 'Carpentry', 'icon': '🪚',
        'color': '#f97316', 'color_light': '#fff7ed',
        'tagline': 'Custom woodwork crafted with precision',
        'description': 'Skilled carpenters for furniture repair, custom builds, and woodwork installations. From kitchen cabinets to bespoke furniture, every piece is crafted with care.',
        'image': 'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=80',
        'rating': 4.8, 'review_count': 980, 'pro_count': 134,
        'starting_price': 599, 'price_unit': 'visit',
        'features': [
            'Experienced master carpenters', 'Custom design available',
            'Quality materials sourced', 'Precision measurements',
            'Installation included', '1-year craftsmanship warranty'
        ],
        'sub_services': [
            {'name': 'Furniture Assembly', 'price': 599, 'duration': '1-3 hrs'},
            {'name': 'Door Repair/Install', 'price': 799, 'duration': '2-3 hrs'},
            {'name': 'Cabinet Making', 'price': 3999, 'duration': '2-4 days'},
            {'name': 'Shelf Installation', 'price': 499, 'duration': '1-2 hrs'},
            {'name': 'Bed & Wardrobe Repair', 'price': 899, 'duration': '2-4 hrs'},
            {'name': 'Custom Furniture', 'price': 5999, 'duration': '5-10 days'},
        ]
    },
    {
        'slug': 'appliance', 'title': 'Appliance Repair', 'icon': '🔌',
        'color': '#ef4444', 'color_light': '#fef2f2',
        'tagline': 'Quick fixes for all home appliances',
        'description': 'Expert repair services for all major home appliances. Our technicians are trained by leading brands to diagnose and fix issues quickly and reliably.',
        'image': 'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=800&q=80',
        'rating': 4.7, 'review_count': 1560, 'pro_count': 178,
        'starting_price': 199, 'price_unit': 'visit',
        'features': [
            'Multi-brand expertise', 'Genuine spare parts used',
            'Quick diagnosis', 'On-site repairs',
            '6-month repair warranty', 'Same-day service available'
        ],
        'sub_services': [
            {'name': 'AC Service & Repair', 'price': 799, 'duration': '1-2 hrs'},
            {'name': 'Washing Machine Repair', 'price': 499, 'duration': '1-2 hrs'},
            {'name': 'Refrigerator Repair', 'price': 599, 'duration': '1-2 hrs'},
            {'name': 'Microwave Repair', 'price': 399, 'duration': '1 hr'},
            {'name': 'Water Purifier Service', 'price': 349, 'duration': '30-60 min'},
            {'name': 'Chimney Service', 'price': 449, 'duration': '1 hr'},
        ]
    },
    {
        'slug': 'pest-control', 'title': 'Pest Control', 'icon': '🛡️',
        'color': '#14b8a6', 'color_light': '#f0fdfa',
        'tagline': 'Keep your home safe and pest-free',
        'description': 'Professional pest control treatments that are safe for your family and pets. We use government-approved chemicals and provide lasting protection against all common pests.',
        'image': 'https://images.unsplash.com/photo-1632935190653-1148c7170a14?w=800&q=80',
        'rating': 4.8, 'review_count': 890, 'pro_count': 89,
        'starting_price': 699, 'price_unit': 'treatment',
        'features': [
            'Government-approved chemicals', 'Safe for kids & pets',
            'Comprehensive treatment plans', 'Follow-up visits included',
            '60-day effectiveness guarantee', 'Eco-friendly options available'
        ],
        'sub_services': [
            {'name': 'Cockroach Treatment', 'price': 699, 'duration': '1-2 hrs'},
            {'name': 'Termite Control', 'price': 1999, 'duration': '2-3 hrs'},
            {'name': 'Bed Bug Treatment', 'price': 1499, 'duration': '2-3 hrs'},
            {'name': 'Mosquito Control', 'price': 899, 'duration': '1-2 hrs'},
            {'name': 'Rodent Control', 'price': 999, 'duration': '1-2 hrs'},
            {'name': 'Full Home Treatment', 'price': 2999, 'duration': '3-4 hrs'},
        ]
    },
    {
        'slug': 'gardening', 'title': 'Gardening', 'icon': '🌿',
        'color': '#22c55e', 'color_light': '#f0fdf4',
        'tagline': 'Beautiful gardens, naturally maintained',
        'description': 'Create and maintain the garden of your dreams. From landscape design to regular maintenance, our plant experts bring nature to life at your doorstep.',
        'image': 'https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=800&q=80',
        'rating': 4.8, 'review_count': 760, 'pro_count': 112,
        'starting_price': 399, 'price_unit': 'visit',
        'features': [
            'Experienced horticulturists', 'Organic options available',
            'Seasonal plant care', 'Landscape design service',
            'Equipment provided', 'Flexible scheduling'
        ],
        'sub_services': [
            {'name': 'Garden Maintenance', 'price': 399, 'duration': '1-2 hrs'},
            {'name': 'Lawn Mowing & Care', 'price': 499, 'duration': '1-2 hrs'},
            {'name': 'Plant Installation', 'price': 799, 'duration': '2-3 hrs'},
            {'name': 'Tree Trimming', 'price': 699, 'duration': '1-3 hrs'},
            {'name': 'Landscape Design', 'price': 2999, 'duration': 'Consultation'},
            {'name': 'Terrace Garden Setup', 'price': 3999, 'duration': '1-2 days'},
        ]
    },
]

REVIEWS_DATA = [
    {
        'service_slug': 'cleaning', 'username': 'priya_sharma',
        'first_name': 'Priya', 'last_name': 'Sharma',
        'rating': 5, 'title': 'Absolutely spotless!',
        'text': 'Local Link transformed how I manage home repairs. Found an amazing cleaning crew within minutes. They were thorough, professional, and left my home sparkling.',
        'helpful_count': 24, 'verified': True
    },
    {
        'service_slug': 'electrical', 'username': 'rashed_ali',
        'first_name': 'Rashed', 'last_name': 'Ali',
        'rating': 5, 'title': 'Transparent and professional',
        'text': 'The transparency in pricing is what sets Local Link apart. I knew exactly what I was paying before the electrician even arrived. No surprises, just great work.',
        'helpful_count': 18, 'verified': True
    },
    {
        'service_slug': 'plumbing', 'username': 'arjun_nair',
        'first_name': 'Arjun', 'last_name': 'Nair',
        'rating': 5, 'title': 'Quick and efficient plumber!',
        'text': 'I booked a plumber in under a minute from my phone and the issue was fixed the same day! Incredibly easy and efficient service.',
        'helpful_count': 31, 'verified': True
    },
    {
        'service_slug': 'painting', 'username': 'meera_kulkarni',
        'first_name': 'Meera', 'last_name': 'Kulkarni',
        'rating': 4, 'title': 'Great painting work',
        'text': 'Got my entire 2BHK painted through Local Link. The painter was professional, color consultation was very helpful, and the finish quality is excellent.',
        'helpful_count': 12, 'verified': True
    },
    {
        'service_slug': 'appliance', 'username': 'suresh_menon',
        'first_name': 'Suresh', 'last_name': 'Menon',
        'rating': 5, 'title': 'AC fixed in 30 minutes!',
        'text': 'My AC stopped working during peak summer. Booked through Local Link and a technician arrived within an hour. Fixed it in 30 minutes. Lifesaver!',
        'helpful_count': 28, 'verified': True
    },
    {
        'service_slug': 'carpentry', 'username': 'fathima_zahra',
        'first_name': 'Fathima', 'last_name': 'Zahra',
        'rating': 5, 'title': 'Beautiful custom wardrobe',
        'text': 'Had a custom wardrobe built for my bedroom. The carpenter was skilled, listened to exactly what I wanted, and delivered perfection.',
        'helpful_count': 15, 'verified': True
    },
]


class Command(BaseCommand):
    help = 'Seed the database with initial services, reviews, and demo users'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Seeding Local Link database...\n')

        # --- Services ---
        for svc_data in SERVICES_DATA:
            features = svc_data.pop('features')
            sub_services = svc_data.pop('sub_services')

            service, created = Service.objects.update_or_create(
                slug=svc_data['slug'],
                defaults=svc_data
            )
            action = 'Created' if created else 'Updated'
            self.stdout.write(f'  {action} service: {service}')

            # Features
            if created:
                for i, feat_text in enumerate(features):
                    ServiceFeature.objects.create(service=service, text=feat_text, order=i)

                for sub in sub_services:
                    SubService.objects.create(service=service, **sub)

        # --- Review Users & Reviews ---
        for rev_data in REVIEWS_DATA:
            user, _ = User.objects.get_or_create(
                username=rev_data['username'],
                defaults={
                    'first_name': rev_data['first_name'],
                    'last_name': rev_data['last_name'],
                    'email': f"{rev_data['username']}@locallink.demo",
                    'role': 'customer',
                }
            )
            if not user.has_usable_password():
                user.set_password('demo1234')
                user.save()

            service = Service.objects.get(slug=rev_data['service_slug'])
            Review.objects.get_or_create(
                user=user, service=service, title=rev_data['title'],
                defaults={
                    'rating': rev_data['rating'],
                    'text': rev_data['text'],
                    'helpful_count': rev_data['helpful_count'],
                    'verified': rev_data['verified'],
                }
            )

        # --- Demo Users ---
        if not User.objects.filter(username='demo_customer').exists():
            customer = User.objects.create_user(
                username='demo_customer', email='customer@locallink.demo',
                password='demo1234', first_name='Demo', last_name='Customer',
                role='customer'
            )
            self.stdout.write(f'  Created demo customer: {customer.email}')

        plumbing = Service.objects.filter(slug='plumbing').first()
        if not User.objects.filter(username='demo_pro').exists():
            pro = User.objects.create_user(
                username='demo_pro', email='pro@locallink.demo',
                password='demo1234', first_name='Demo', last_name='Pro',
                role='pro', category=plumbing
            )
            self.stdout.write(f'  Created demo pro: {pro.email}')

        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully!'))
        self.stdout.write(f'  Services: {Service.objects.count()}')
        self.stdout.write(f'  Sub-services: {SubService.objects.count()}')
        self.stdout.write(f'  Reviews: {Review.objects.count()}')
        self.stdout.write(f'  Users: {User.objects.count()}')
        self.stdout.write(f'\n  Demo login: customer@locallink.demo / demo1234')
        self.stdout.write(f'  Pro login:  pro@locallink.demo / demo1234')
