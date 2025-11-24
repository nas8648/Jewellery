from django.db import models

# About
class AboutUs(models.Model):
    content = models.TextField()

    def __str__(self):
        return "About Us Page"


# Product


class Product(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    img_url = models.CharField(max_length=500)
    # created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



# Contact
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
