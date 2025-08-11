from django.db import models
from django.utils import timezone

class Expense(models.Model):
    """
    Represents a single expense entry.
    """
    CATEGORY_CHOICES = [
        ('Food', 'Food'),
        ('Transport', 'Transport'),
        ('Housing', 'Housing'),
        ('Entertainment', 'Entertainment'),
        ('Health', 'Health'),
        ('Other', 'Other'),
    ]

    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    date = models.DateField(default=timezone.now)

    def __str__(self):
        """
        String representation of the Expense object.
        """
        return f"{self.description} - ${self.amount}"

    class Meta:
        ordering = ['-date']
