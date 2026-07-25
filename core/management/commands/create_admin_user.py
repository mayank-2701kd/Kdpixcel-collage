from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Create a default admin superuser if it does not already exist.'

    def handle(self, *args, **options):
        User = get_user_model()

        username = 'admin'
        email = 'mayankit000@gmail.com'
        password = '1*auG2008'

        # Check if the admin user already exists
        if User.objects.filter(username=username).exists():
            self.stdout.write(
                self.style.WARNING(f'Admin user "{username}" already exists. Skipping creation.')
            )
            return

        # Create the superuser
        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )
        self.stdout.write(
            self.style.SUCCESS(f'Admin superuser "{username}" created successfully with email {email}.')
        )

