from django.db import models

# Create your models here.
class Post(models.Model):
    name = models.CharField(max_length=30)
    text = models.CharField(max_length=100)
    date = models.DateField()


    POST_SIZE = {
        "S": "Small",
        "M": "Medium",
        "L": "Large",
    }

    post_size = models.CharField(max_length=1, choices=POST_SIZE)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)



class Student(models.Model):
    name = models.CharField(max_length=60)
    roll_number = models.CharField()
    city = models.CharField(max_length=100)


