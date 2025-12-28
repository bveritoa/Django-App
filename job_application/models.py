from django.db import models

class Form(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField()
    date = models.DateField()
    occupation = models.CharField(max_length=80)

    # this magic method is made to have readable data from object
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

