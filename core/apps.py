from django.apps import AppConfig
from django.db.models.signals import post_migrate


def create_default_admin(sender, **kwargs):
    """Create the default admin superuser after migrations if it doesn't exist."""
    from django.core.management import call_command
    call_command('create_admin_user', verbosity=0)


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        post_migrate.connect(create_default_admin, sender=self)
