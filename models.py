from django.db import models
from django.contrib.auth.models import User


class UserPersonalModel(models.Model):


    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.TextField(null=True, blank=True)   
    phone = models.IntegerField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)


def __str__(self):
    return self.firstname, self.lastname, self.age,self.address,self.phone,self.city,self.state,self.country

class UserPredictModel(models.Model):
    Age = models.IntegerField()
    Gender = models.CharField(max_length=100)

    Hx_Radiothreapy = models.FloatField()
    Thyroid_Function = models.CharField(max_length=100)
    Physical_Examination = models.FloatField()
    Adenopathy = models.FloatField()
    Pathology = models.FloatField()
    Focality = models.FloatField()
    Response = models.FloatField()
    Recurred = models.FloatField()
    T3_measured = models.FloatField()
    T3 = models.FloatField()
    TT4_measured = models.FloatField()
    TT4 = models.FloatField()
    TSH = models.FloatField()
    
    

    def __str__(self):
        return f"Prediction: {self.Thyroid_Function}"
    