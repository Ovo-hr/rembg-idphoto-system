from pathlib import Path
import numpy as np
import cv2
from rembg import remove, new_session
from PIL import Image

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# 一寸照 300dpi：295 × 413
PHOTO_W, PHOTO_H = 295, 413

BG_COLORS = {
    "white": (255, 255, 255, 255),
    "blue": (67, 142, 219, 255),
    "red": (255, 0, 0, 255),
}

# 只创建一次模型会话
SESSION = new_session("u2netp")

def show_in_opencv(title, pil_img):
    # PIL 是 RGB，OpenCV 要 BGR
    img_bgr = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    cv2.namedWindow(title, cv2.WINDOW_NORMAL)
    cv2.imshow(title, img_bgr)
    print("在弹出的图片窗口里按任意键继续……")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def make_id_photo(input_path: Path):
    original = Image.open(input_path).convert("RGBA")
    cut = remove(original, session=SESSION)

    # 等比缩放到覆盖一寸画布
    scale = max(PHOTO_W / cut.width, PHOTO_H / cut.height)
    new_w = int(cut.width * scale)
    new_h = int(cut.height * scale)
    cut_resized = cut.resize((new_w, new_h), Image.LANCZOS)

    # 居中裁切
    left = (new_w - PHOTO_W) // 2
    top = (new_h - PHOTO_H) // 2
    cut_cropped = cut_resized.crop((left, top, left + PHOTO_W, top + PHOTO_H))

    results = []
    for name, color in BG_COLORS.items():
        bg = Image.new("RGBA", (PHOTO_W, PHOTO_H), color)
        bg.alpha_composite(cut_cropped)

        final = bg.convert("RGB")
        out_path = OUTPUT_DIR / f"{input_path.stem}_{name}.jpg"
        final.save(out_path, quality=95, dpi=(300, 300))

        # OpenCV 独立窗口
        show_in_opencv(out_path.name, final)

        results.append(out_path)
    return results

def main():
    exts = {".jpg", ".jpeg", ".png"}
    files = [p for p in INPUT_DIR.iterdir() if p.suffix.lower() in exts]

    if not files:
        print("input 里没有图片")
        return

    for f in files:
        outs = make_id_photo(f)
        print(f"处理完成：{f.name}")
        for o in outs:
            print("  ->", o)

if __name__ == "__main__":
    main()
