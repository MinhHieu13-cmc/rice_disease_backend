import torch
import torchvision.transforms as transforms
from PIL import Image, ImageOps
from torchvision import models
import os
import random

# 👇 Custom transform: RandomColorInversion (phải dùng đúng)
class RandomColorInversion:
    def __init__(self, prob=0.3):
        self.prob = prob

    def __call__(self, img):
        if random.random() < self.prob:
            return ImageOps.invert(img.convert('RGB'))
        return img

# ===== Load model architecture and weights =====
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model = models.mobilenet_v3_small(pretrained=False)
model.classifier[3] = torch.nn.Linear(model.classifier[3].in_features, 2)
model_path = os.path.join(os.path.dirname(__file__), "is_rice_leaf.pth")
model.load_state_dict(torch.load(model_path, map_location=device))
model.eval()
model.to(device)

# ===== Transform phải giống lúc training =====
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    RandomColorInversion(prob=0.3),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225])
])

# ===== Hàm kiểm tra ảnh có phải lá lúa hay không =====
def is_rice_leaf(image_pil, threshold=0.5):
    """
    Trả về True nếu ảnh là lá lúa, False nếu không.
    """
    image = transform(image_pil).unsqueeze(0).to(device)
    with torch.no_grad():
        output = model(image)
        probs = torch.softmax(output, dim=1)
        rice_prob = probs[0][1].item()  # class 1 = là lá lúa
    return rice_prob >= threshold
