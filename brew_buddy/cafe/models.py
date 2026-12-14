from django.db import models

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ("Coffee", "Coffee"),
        ("Tea", "Tea"),
        ("Cold Drinks", "Cold Drinks"),
        ("Snacks", "Snacks"),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField(max_length=300)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="Coffee")
    price = models.DecimalField(max_digits=7, decimal_places=2)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name
