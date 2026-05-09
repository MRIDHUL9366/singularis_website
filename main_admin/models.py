from django.db import models



class Course(models.Model):
    title = models.CharField(max_length=200)  # Course title
    image = models.ImageField(upload_to='course_images/')  # Course thumbnail
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)  # Rating like 4.5
    description = models.TextField(blank=True, null=True)  # Course explanation

    def __str__(self):
        return self.title

