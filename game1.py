import random

gametype = ["sang", "kaghaz", "gheychi"]
you_point = 0
computer_point = 0

while True:
    # دریافت انتخاب کاربر
    you = input("entekhab kon (sang, kaghaz, gheychi): ").lower()
    
    # تولید انتخاب تصادفی کامپیوتر
    computer = random.choice(gametype)
    
    # بررسی شرایط برنده
    if you == computer:
        print("Mosavi!")
    elif (you == "sang" and computer == "gheychi") or \
         (you == "kaghaz" and computer == "sang") or \
         (you == "gheychi" and computer == "kaghaz"):
        you_point += 1
        print(f"Shoma bordid! {you} bar {computer}")
    else:
        computer_point += 1
        print(f"Computer bord! {computer} bar {you}")
    
    # نمایش امتیازات
    print(f"Emtiyazha: Shoma {you_point} - Computer {computer_point}\n")
    
    # بررسی پایان بازی
    if you_point >= 3 or computer_point >= 3:
        break

# نتیجه نهایی
if you_point > computer_point:
    print(f"*** Shoma barande shodid! {you_point} - {computer_point} ***")
else:
    print(f"*** Computer barande shod! {computer_point} - {you_point} ***")