import cv2
import numpy as np
import os

# مسیر صحیح تصویر (با توجه به فایل‌های موجود)
image_path = r'C:\Users\sadra\Desktop\ailern\test.jfif'  # تغییر به نام صحیح

# 1. بررسی وجود فایل
if not os.path.exists(image_path):
    print(f"خطا: فایل در مسیر {image_path} وجود ندارد!")
    print("فایل‌های موجود در پوشه:")
    folder = r'C:\Users\sadra\Desktop\ailern'
    for f in os.listdir(folder):
        print(f" - {f}")
    exit()

# 2. خواندن تصویر
image = cv2.imread(image_path)

if image is None:
    print("فایل وجود دارد اما OpenCV نمی‌تواند آن را بخواند!")
    print("دلایل احتمالی:")
    print("- فرمت فایل پشتیبانی نمی‌شود")
    print("- فایل خراب است")
    print("- پسوند فایل با محتوای آن مطابقت ندارد")
    
    # راهکار: تبدیل فرمت با PIL
    from PIL import Image
    try:
        # خواندن با PIL
        img_pil = Image.open(image_path)
        print("تصویر با PIL با موفقیت خوانده شد!")
        
        # ذخیره به فرمت JPG
        new_path = os.path.splitext(image_path)[0] + ".jpg"
        img_pil.save(new_path)
        print(f"فایل به {new_path} تبدیل شد!")
        
        # خواندن مجدد با OpenCV
        image = cv2.imread(new_path)
        if image is not None:
            print("اکنون تصویر با OpenCV خوانده می‌شود!")
    except Exception as e:
        print(f"خطا در تبدیل فرمت: {e}")
        exit()
else:
    print("تصویر با موفقیت خوانده شد!")

# 3. پردازش تصویر
if image is not None:
    print(f"ابعاد تصویر: {image.shape}")
    
    # ایجاد تصویر خاکستری
    if len(image.shape) == 3:
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray_image = image
    
    # ذخیره تصویر جدید
    output_path = r'C:\Users\sadra\Desktop\ailern\test_gray.jpg'
    cv2.imwrite(output_path, gray_image)
    print(f"تصویر خاکستری ذخیره شد: {output_path}")
    
    # نمایش تصویر
    cv2.imshow('Gray Image', gray_image)
    cv2.waitKey(3000)  # نمایش به مدت 3 ثانیه
    cv2.destroyAllWindows()
else:
    print("پردازش تصویر انجام نشد!")

