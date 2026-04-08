from rest_framework import serializers
from .models import Image

class ImageWriteSerializer(serializers.ModelSerializer):
  class Meta:
    model = Image
    fields = ['content']