from django.db import models
import random
class Node(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField(blank=True)
    color = models.CharField(max_length=20, default='#0f0f0f')
    created_at = models.DateTimeField(auto_now_add=True)
    def random_fail(self):
        return random.choice([True, False, False])  # ~33% fail chance
    def __str__(self):
        return self.title
