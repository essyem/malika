from django.db import models


class Lead(models.Model):
    """Direct message / inquiry lead captured from the Al Malika website."""

    SERVICE_CHOICES = [
        ('sales', 'Computer & Laptop Sales'),
        ('service', 'Hardware & Chip-Level Service'),
        ('accessories', 'Accessories & Peripherals'),
        ('toners', 'Printer Toners & Cartridges'),
        ('networking', 'Networking & IT Support'),
        ('other', 'General Inquiry'),
    ]

    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('qualified', 'Qualified'),
        ('closed', 'Closed'),
    ]

    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    email = models.EmailField(blank=True)
    service_interest = models.CharField(
        max_length=30,
        choices=SERVICE_CHOICES,
        default='sales',
    )
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.phone}) — {self.get_status_display()}"
