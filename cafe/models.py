from django.db import models

class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    date = models.DateField()
    guests = models.PositiveIntegerField()
    type = models.CharField(max_length=50, default="Cafe")  # Art or Cafe

    def __str__(self):
        return f"{self.name} - {self.date} ({self.type})"

#class ArtActivity(models.Model):
 #   name = models.CharField(max_length=100)
   # description = models.TextField()
#     price = models.IntegerField()

 #   def __str__(self):
  #      return self.name


#class CafeItem(models.Model):
 #   name = models.CharField(max_length=100)
   # description = models.TextField()
   # price = models.IntegerField()

   # def __str__(self):
    #    return self.name



     #   from django.db import models

class ArtActivity(models.Model):
    CATEGORY_CHOICES = (
        ('painting', 'Painting'),
        ('pottery', 'Pottery'),
        ('sketch', 'Sketch'),
    )

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    image = models.URLField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.name


class CafeItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    image = models.URLField()

    def __str__(self):
        return self.name

# Create your models here.
