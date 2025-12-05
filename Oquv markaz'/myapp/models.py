from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class LearningCenter(models.Model):
    name = models.CharField(max_length=120)
    desc = models.TextField()
    year = models.IntegerField()
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name