from django.db import models
import os
# Create your models here.



  
def otfAssignRoute(instance,filename):
  return os.path.join('', instance.topic, filename)

class Image(models.Model):
  topic = models.CharField(max_length=30) #TODO: USE *TEXT CHOICES*
  content = models.ImageField(upload_to=otfAssignRoute)
  
  def __str__(self) -> str:
    return "image"
  
  