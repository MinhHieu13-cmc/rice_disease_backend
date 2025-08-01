import torch
import torchvision.transforms as T
from PIL import Image
import timm
import os
from .is_rice_leaf_detector import is_rice_leaf

# ===== 1. LABEL MAPPING =====
label_map = {
    "bacterial_leaf_blight": "Cháy lá",
    "bacterial_leaf_streak": "Vệt lá",
    "bacterial_panicle_blight": "Bạc lá bông",
    "blast": "Đạo ôn",
    "brown_spot": "Đốm nâu",
    "dead_heart": "Tâm chết",
    "downy_mildew": "Mốc sương",
    "hispa": "Hispa",
    "normal": "Bình thường",
    "rice_sheath_blight": "Cháy bẹ lá lúa",
    "smut": "Than đen",
    "tungro": "Tungro"
}
english_labels = list(label_map.keys())

# ===== 2. Load mô hình một lần khi file được import =====
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model_path = os.path.join(os.path.dirname(__file__), "rice_disease_model.pth")

checkpoint = torch.load(model_path, map_location=device, weights_only=False)
model = timm.create_model("regnetx_008", pretrained=False, num_classes=12)
model.load_state_dict(checkpoint['model_state_dict'])
model.eval()
model.to(device)

# ===== 3. Transform cho ảnh =====
transform = T.Compose([
    T.Resize((224, 224)),
    T.ToTensor(),
    T.Normalize(mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225])
])

# ===== 4. Hàm dự đoán chính =====
def du_doan_benh_tu_anh_pil(image_pil):
    # Bước 1: Kiểm tra có phải ảnh lá lúa không
    if not is_rice_leaf(image_pil):
        return {
            "message": "Ảnh không phải là lá lúa"
        }

    # Bước 2: Dự đoán bệnh nếu là lá lúa
    input_tensor = transform(image_pil).unsqueeze(0).to(device)
    with torch.no_grad():
        output = model(input_tensor)
        probs = torch.softmax(output, dim=1)
        conf, idx = probs.max(dim=1)
        label_en = english_labels[idx.item()]
        label_vi = label_map[label_en]

    return {
        "ten_benh": label_vi,
        "ten_benh_en": label_en,
        "do_tin_cay": float(conf.item())
    }


