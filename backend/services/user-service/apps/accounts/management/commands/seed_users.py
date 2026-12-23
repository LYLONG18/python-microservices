from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.accounts.models import CustomerAddress

User = get_user_model()

DEMO_ACCOUNTS = [
    {
        "email": "admin@example.com",
        "username": "admin",
        "first_name": "System",
        "last_name": "Admin",
        "phone": "000000001",
        "telegram": "demo-contact-1",
        "password": "AdminPassword123!",
        "is_staff": True,
        "is_superuser": True,
        "address": {
            "city_province": "Phnom Penh",
            "khan_district": "Daun Penh",
            "sangkat_commune": "Phsar Thmey I",
            "street_address": "1 Sample Street",
            "landmark": "Example Building 1",
        }
    },
    {
        "email": "shopper.one@example.com",
        "username": "demo_shopper_1",
        "first_name": "Demo",
        "last_name": "One",
        "phone": "000000002",
        "telegram": "demo-contact-2",
        "password": "Password123!",
        "address": {
            "city_province": "Phnom Penh",
            "khan_district": "Chamkarmon",
            "sangkat_commune": "Boeung Keng Kang 1 (BKK1)",
            "street_address": "2 Sample Street",
            "landmark": "Example Building 2",
        }
    },
    {
        "email": "shopper.two@example.com",
        "username": "demo_shopper_2",
        "first_name": "Demo",
        "last_name": "Two",
        "phone": "000000003",
        "telegram": "demo-contact-3",
        "password": "Password123!",
        "address": {
            "city_province": "Siem Reap",
            "khan_district": "Krong Siem Reap",
            "sangkat_commune": "Sala Kamreuk",
            "street_address": "3 Sample Street",
            "landmark": "Example Building 3",
        }
    }
]

class Command(BaseCommand):
    help = "Seeds standard demo user accounts and default addresses."

    def handle(self, *args, **options):
        self.stdout.write("Seeding demo accounts into user_db...")
        for data in DEMO_ACCOUNTS:
            addr_data = data.pop("address")
            password = data.pop("password")
            user, created = User.objects.get_or_create(
                email=data["email"],
                defaults={
                    "username": data["username"],
                    "first_name": data["first_name"],
                    "last_name": data["last_name"],
                    "phone": data["phone"],
                    "telegram": data["telegram"],
                }
            )
            is_staff = data.get("is_staff", False)
            is_superuser = data.get("is_superuser", False)
            user.is_staff = is_staff
            user.is_superuser = is_superuser
            user.set_password(password)
            user.save()

            CustomerAddress.objects.update_or_create(
                user=user,
                is_default=True,
                defaults={
                    "full_name": f"{user.first_name} {user.last_name}",
                    "phone": user.phone,
                    "telegram": user.telegram,
                    "city_province": addr_data["city_province"],
                    "khan_district": addr_data["khan_district"],
                    "sangkat_commune": addr_data["sangkat_commune"],
                    "street_address": addr_data["street_address"],
                    "landmark": addr_data["landmark"],
                }
            )
            action = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f"{action} demo user: {user.email}"))
        self.stdout.write(self.style.SUCCESS("Demo users successfully seeded!"))
