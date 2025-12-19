from django.db import models


class Item(models.Model):
    article = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=10)
    price = models.IntegerField()
    supplier = models.CharField(max_length=100)
    producer = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    discount = models.IntegerField()
    amount = models.IntegerField()
    description = models.CharField(max_length=200)
    image = models.CharField(max_length=100)
