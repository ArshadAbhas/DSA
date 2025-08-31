import cv2
import numpy as np
from PIL import Image

# === UTILITY FUNCTIONS ===

def get_average_hsl(image):
    hls = cv2.cvtColor(image, cv2.COLOR_BGR2HLS)
    h, l, s = cv2.split(hls)
    return np.mean(h), np.mean(l), np.mean(s)

def adjust_hsl(image, target_h, target_l, target_s):
    hls = cv2.cvtColor(image, cv2.COLOR_BGR2HLS).astype(np.float32)
    h, l, s = cv2.split(hls)

    # Compute deltas
    delta_h = target_h - np.mean(h)
    delta_l = target_l - np.mean(l)
    delta_s = target_s - np.mean(s)

    # Apply adjustments
    h = (h + delta_h) % 180
    l = np.clip(l + delta_l, 0, 255)
    s = np.clip(s + delta_s, 0, 255)

    adjusted_hls = cv2.merge((h, l, s)).astype(np.uint8)
    return cv2.cvtColor(adjusted_hls, cv2.COLOR_HLS2BGR)

# === PATHS ===

face_image_path = r"C:\Users\Asus\PycharmProjects\pythonProject3\.venv\Dataset\newdsface\shit.jpg"
default_skin_path = r"C:\Users\Asus\PycharmProjects\pythonProject3\.venv\Dataset\newdsface\texture2.jpg"
mask_path = r"C:\Users\Asus\PycharmProjects\pythonProject3\.venv\Dataset\newdsface\mask2.jpg"
inpaint_mask_path = r"C:\Users\Asus\PycharmProjects\pythonProject3\.venv\Dataset\newdsface\brushmaks.jpgge_mask.png"

output_dir = r"C:\Users\Asus\PycharmProjects\pythonProject3\.venv\Dataset\output"
masked_image_path = output_dir + r"\masked_image.jpg"
adjusted_skin_path = output_dir + r"\adjusted_skin.jpg"
final_texture_path = output_dir + r"\replaced_texture1.png"
inpainted_image_path = output_dir + r"\inpainted_final.jpg"

# === STEP 1: Mask face region ===

input_image = cv2.imread(face_image_path)
mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
mask = cv2.resize(mask, (input_image.shape[1], input_image.shape[0]))
_, mask_binary = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)

output_image = input_image.copy()
output_image[mask_binary == 255] = [0, 0, 0]

cv2.imwrite(masked_image_path, output_image)
print(f"✅ Masked image saved to: {masked_image_path}")

# === STEP 2: Adjust skin tone ===

face_texture = cv2.imread(masked_image_path)
default_skin = cv2.imread(default_skin_path)

# Pick color from pixel (x, y)
image_pil = Image.open(face_image_path)
x, y = 55, 185
avg_skin_rgb = image_pil.getpixel((x, y))  # RGB
print("Picked skin tone (RGB):", avg_skin_rgb)

# Convert to HLS
picked_rgb_np = np.uint8([[avg_skin_rgb]])
picked_hls = cv2.cvtColor(picked_rgb_np, cv2.COLOR_RGB2HLS)[0][0]
target_h, target_l, target_s = map(float, picked_hls)
print(f"Target HLS: H={target_h:.2f}, L={target_l:.2f}, S={target_s:.2f}")

adjusted_skin = adjust_hsl(default_skin, target_h, target_l, target_s)
cv2.imwrite(adjusted_skin_path, adjusted_skin)
print(f"✅ Adjusted skin saved to: {adjusted_skin_path}")

# === STEP 3: Replace black regions with adjusted skin ===

main_img = Image.open(masked_image_path).convert("RGBA")
default_img = Image.open(adjusted_skin_path).convert("RGBA")
main_img = main_img.resize(default_img.size)

main_np = np.array(main_img)
default_np = np.array(default_img)

# Create mask where main image is black
black_mask = np.all(main_np[:, :, :3] < [10, 10, 10], axis=-1)
result_np = main_np.copy()
result_np[black_mask] = default_np[black_mask]

# Save result
result_img = Image.fromarray(result_np, "RGBA")
result_img.save(final_texture_path)
print(f"✅ Final texture saved to: {final_texture_path}")



# === STEP 4: Inpainting ===

image = cv2.imread(final_texture_path, cv2.IMREAD_COLOR)
inpaint_mask = cv2.imread(inpaint_mask_path, cv2.IMREAD_GRAYSCALE)

# 🛠 Resize mask to match image size
inpaint_mask = cv2.resize(inpaint_mask, (image.shape[1], image.shape[0]))

# Apply inpainting
output = cv2.inpaint(image, inpaint_mask, 3, cv2.INPAINT_TELEA)
cv2.imwrite(inpainted_image_path, output)
print(f"✅ Inpainted image saved to: {inpainted_image_path}")

# === SHOW FINAL RESULT ===

cv2.imshow("Inpainted Image", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
