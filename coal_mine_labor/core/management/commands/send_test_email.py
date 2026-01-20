from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.conf import settings


class Command(BaseCommand):
    help = 'Send a test email using configured EMAIL_BACKEND and settings'

    def add_arguments(self, parser):
        parser.add_argument('--to', nargs='+', help='Recipient email addresses', required=True)
        parser.add_argument('--subject', default='Test Email from coal_mine_labor')
        parser.add_argument('--message', default='This is a test email sent from the Django management command.')

    def handle(self, *args, **options):
        to = options['to']
        subject = options['subject']
        message = options['message']
        from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', 'no-reply@example.com')
        sent = send_mail(subject, message, from_email, to)
        if sent:
            self.stdout.write(self.style.SUCCESS(f'Successfully sent test email to: {to}'))
        else:
            self.stdout.write(self.style.ERROR('Failed to send test email (no recipients or backend error)'))
