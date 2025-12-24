from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


# ...existing code...
class EmailVerification(models.Model):
    # ...existing fields...
    objects = models.Manager()
    # ...existing methods...
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="email_verification"
    )
    code = models.CharField(max_length=6)
    verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        """
        OTP expires after 10 minutes
        """
        return timezone.now() > self.created_at + timedelta(minutes=10)

    def __str__(self):
        return f"{self.user} - Verified: {self.verified}"
