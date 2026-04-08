from rest_framework import generics, viewsets
from rest_framework.response import Response

from .models import Image
from .serializers import ImageWriteSerializer
from .model import classify_image,setup_model
from PIL import Image as pImage
import numpy as np


class ImageViewSet(viewsets.ModelViewSet):
  queryset = Image.objects.all()
  serializer_class = ImageWriteSerializer
  
  def perform_create(self, serializer):
    model, processor = setup_model()
    topics = ["matrimonio","familia","empresa"]
    img = pImage.open(serializer.validated_data['content'])
    
    probs = classify_image(img,topics,model,processor)
    
    topic = topics[np.argmax(probs)]
    serializer.save(topic=topic)
  
# CREATE AND GET ALL
# class ImageListCreateView(generics.ListCreateAPIView):
#   queryset = Image.objects.all()
#   serializer_class = ImageSerializer
  
#   def perform_create(self, serializer):
#     modified_title = f"modified_name {serializer.validated_data.get('title')}"
#     serializer.save(title = modified_title)
  
  
  
# #INDIVIDUAL CRUD
# class ImageUpdateView(generics.RetrieveUpdateDestroyAPIView):
#   queryset = Image.objects.all()
#   serializer_class = ImageSerializer
  
  

# VIEWSET CLASS

