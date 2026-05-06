
# import torch
# from torchvision import models, transforms
# from torchvision.models import ResNet50_Weights
# from PIL import Image

# # Load model with new API
# weights = ResNet50_Weights.DEFAULT
# model = models.resnet50(weights=weights)
# model.eval()

# # Use recommended preprocessing
# transform = weights.transforms()
# paths = ['app/images/bottle1.jpg', 'app/images/boar.jpg', 'app/images/cat.jpg', 'app/images/tiger.jpg']
# for images in paths:
#     # Load image
#     img = Image.open(images).convert("RGB")
#     img = transform(img).unsqueeze(0)

#     # Predict
#     with torch.no_grad():
#         outputs = model(img)

#     # Get predicted class
#     _, predicted = torch.max(outputs, 1)

#     weights = ResNet50_Weights.DEFAULT
#     categories = weights.meta["categories"]

#     print("Predicted label:", categories[predicted.item()])