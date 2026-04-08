import torch
from PIL import Image
from transformers import AutoProcessor, AutoModel
from deep_translator import GoogleTranslator

device = "cuda" if torch.cuda.is_available() else "cpu"

# cargar modelo y processor
model = AutoModel.from_pretrained("google/siglip2-base-patch16-224")
processor = AutoProcessor.from_pretrained("google/siglip2-base-patch16-224")

model.eval()

# imagen
image = Image.open("/home/carlos/proyectos/image_classificator/backend/media/test/lavendicionlogo.png").convert("RGB")

# tus tópicos (input del usuario)
labels_raw = ["boda", "retrato", "paisaje", "producto","dibujo","cara"]
labels = []


for label in labels_raw:
  trans = GoogleTranslator(source='auto', target='en').translate(label)
  labels.append(trans)



# convertir labels a prompts (importante)
texts = [f"a picture relate {label}" for label in labels]

# procesar
inputs = processor(
    text=texts,
    images=image,
    return_tensors="pt",
    padding=True
)

with torch.no_grad():
    outputs = model(**inputs)

# logits imagen-texto
logits_per_image = outputs.logits_per_image
probs = logits_per_image.softmax(dim=1)

# mostrar resultados
for label, prob in zip(labels, probs[0]):
  
    print(label, float(prob))