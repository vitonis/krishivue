import torch
from torchvision import models
import torch.nn as nn
from PIL import Image
from src.features.image_transforms import get_image_transforms
from src.utils.common import get_config
from src.utils.io_helpers import load_torch_model

def detect_pest(image_path):
    paths = get_config("paths")
    params = get_config("model_params")["efficientnet_pest"]

    # Recreate model architecture
    model = models.efficientnet_b0()
    num_ftrs = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(num_ftrs, params['num_classes'])

    # Load weights
    # model = load_torch_model(model, paths['models']['efficientnet_model'])
    model.eval()

    _, val_transforms = get_image_transforms()

    img = Image.open(image_path).convert('RGB')
    img_t = val_transforms(img)
    batch_t = torch.unsqueeze(img_t, 0)

    with torch.no_grad():
        output = model(batch_t)
        _, predicted = torch.max(output, 1)

    return predicted.item()

if __name__ == "__main__":
    # Example usage:
    # pest_id = detect_pest('app/uploads/test_leaf.jpg')
    # print(f"Detected pest class: {pest_id}")
    pass
