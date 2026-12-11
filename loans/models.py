from django.db import models


class Products(models.Model):
    title = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'product'
        verbose_name_plural = 'products'


class Request_product(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    start_date = models.DateTimeField(auto_now_add=True, blank=True)
    end_date = models.DateTimeField(blank=True)

    def __str__(self):
        return self.product.title

    class Meta:
        verbose_name = 'product_request'
        verbose_name_plural = 'products_requests'