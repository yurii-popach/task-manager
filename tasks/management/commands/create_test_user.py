from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create a demo user if it does not already exist"

    def handle(self, *args, **options):
        user_model = get_user_model()
        username = "user"
        password = "user12345"

        if not user_model.objects.filter(username=username).exists():
            user_model.objects.create_user(
                username=username,
                password=password,
            )
            self.stdout.write(
                self.style.SUCCESS(f'Created user "{username}"')
            )
        else:
            self.stdout.write(
                self.style.WARNING(f'User "{username}" already exists')
            )
