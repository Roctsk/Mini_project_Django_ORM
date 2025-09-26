from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.name
    

class Review (models.Model):
    author = models.CharField(max_length=200)
    text = models.TextField()
    raiting = models.IntegerField()
    product = models.ForeignKey(Product,related_name='reviews',on_delete=models.CASCADE)

    def __str__(self):
        return f"Відгук зроблений {self.author} (Rating:{self.raiting})"
    
