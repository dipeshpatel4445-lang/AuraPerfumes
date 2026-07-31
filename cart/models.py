from django.db import models
from django.contrib.auth.models import User
from products.models import Perfume

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    perfume = models.ForeignKey(Perfume, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_total(self):
        return self.perfume.price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.perfume.title}"