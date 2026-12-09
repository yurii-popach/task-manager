from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create or update test user 'user' with password 'user12345'"

    def handle(self, *args, **options):
        user_model = get_user_model()
        username = "user"
        password = "user12345"

        user, created = user_model.objects.get_or_create(
            username=username,
            defaults={"email": "user@example.com"},
        )
        user.set_password(password)
        user.save()

        if created:
            self.stdout.write(self.style.SUCCESS(f"Created test user '{username}'"))
        else:
            self.stdout.write(self.style.SUCCESS(f"Updated test user '{username}'"))
