import platform
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

# ------------------------------
# شبیه‌سازی اطلاعات سیستم
# ------------------------------
def ip():
    return "123.45.67.89"  # IP ساختگی

def pl():
    return "💻 System: Windows\n⛓️ Release: 10\n⛓️ Version: 21H2"  # اطلاعات ساختگی

# ------------------------------
# شبیه‌سازی اسکرین‌شات
# ------------------------------
def img():
    im = Image.new("RGB", (400, 300), color=(73, 109, 137))
    d = ImageDraw.Draw(im)
    d.text((10,10), "This is a sample screenshot", fill=(255,255,0))
    
    bio = BytesIO()
    im.save(bio, format="JPEG")
    bio.seek(0)
    bio.name = "screenshot.jpg"
    return bio

# ------------------------------
# شبیه‌سازی لیست پروسس‌ها
# ------------------------------
def proc():
    fake_processes = "python.exe\nchrome.exe\nnotepad.exe"
    bio = BytesIO()
    bio.write(fake_processes.encode("utf-8"))
    bio.seek(0)
    bio.name = "processes.txt"
    return bio

# ------------------------------
# نمایش نمونه خروجی
# ------------------------------
if __name__ == "__main__":
    print("Sample IP:", ip())
    print("System Info:\n", pl())

    screenshot = img()
    processes = proc()
    print(f"Generated files: {screenshot.name}, {processes.name}")
