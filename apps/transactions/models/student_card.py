from django.db import models


class StudentCard(models.Model):
    card_number = models.CharField(max_length=16)
    year = models.CharField(max_length=2)
    month = models.CharField(max_length=2)
    cvc_vcv = models.CharField(max_length=8)
    student_card_full_name = models.CharField(max_length=150)

    save_date = models.DateTimeField(auto_now_add=True)
    student = models.ForeignKey("students.Students", on_delete=models.CASCADE)
