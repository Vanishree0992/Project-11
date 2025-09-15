from django.db import models

# Create your models here.
# models.py
class ApproachForm(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    email = models.EmailField()
    therapy_days = models.CharField(max_length=10)
    family_members_count = models.IntegerField()
    address = models.TextField()
    time_availability = models.CharField(max_length=50)
    current_city = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)