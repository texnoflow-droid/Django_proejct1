from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Phone(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='phones', null=True, blank=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image_url = models.URLField(max_length=500, null=True, blank=True) # Rasm uchun link

    def __str__(self):
        return self.name
