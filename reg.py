import numpy as np
import pandas as pd
import seaborn as sns
from sklearn import linear_model
import sklearn.metrics as sm
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import os

# خواندن فایل
file_path = 'C:/Users/sadra/Desktop/ailern/co2.csv'
if os.path.exists(file_path):
    df = pd.read_csv(file_path, encoding='utf-8-sig')
    print("فایل با موفقیت خوانده شد!")
    print("ستون‌های دیتافریم:", df.columns.tolist())
    print(df.head())
else:
    print(f"خطا: فایل {file_path} یافت نشد!")
    exit()

# بررسی وجود ستون‌ها
required_columns = ['out1', 'fuelcomb', 'cylandr']
for col in required_columns:
    if col not in df.columns:
        print(f"خطا: ستون '{col}' در دیتافریم یافت نشد!")
        exit()

# رسم نمودارها
sns.countplot(x='out1', data=df)
plt.figure(figsize=(9, 9))
sns.heatmap(df.corr(), annot=True)
plt.show()

# آماده‌سازی داده‌ها برای مدل
try:
    x = df.drop(['out1', 'fuelcomb', 'cylandr'], axis=1)  # فقط ستون engine باقی می‌ماند
    y = df['out1']
    print("داده‌های X و y با موفقیت آماده شدند!")

    # تقسیم داده‌ها به آموزشی و آزمایشی
    X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    # آموزش مدل رگرسیون خطی
    reg_linear = linear_model.LinearRegression()
    reg_linear.fit(X_train, y_train)

    # پیش‌بینی برای داده‌های آزمایشی
    y_test_pred = reg_linear.predict(X_test)
    print("پیش‌بینی‌ها برای داده‌های آزمایشی:", y_test_pred)

    # ارزیابی مدل
    print("R2 Score:", sm.r2_score(y_test, y_test_pred))

    # پیش‌بینی برای مقدار جدید
    p206 = pd.DataFrame([[1.36]], columns=['engine'])  # استفاده از دیتافریم با نام ستون
    co2 = reg_linear.predict(p206)
    print("پیش‌بینی CO2 برای engine=1.36:", co2[0])  # چاپ مقدار پیش‌بینی‌شده

except KeyError as e:
    print(f"خطا: {e} - لطفاً نام ستون‌ها را بررسی کنید.")

p206 = pd.DataFrame([[2.0], [3.5]], columns=['engine'])
co2 = reg_linear.predict(p206)
print("پیش‌بینی‌های CO2 برای engine‌ها:", co2)
plt.scatter(x, y, color='blue', label='داده‌های واقعی')
plt.plot(x, reg_linear.predict(x), color='red', label='خط رگرسیون')
plt.xlabel('حجم موتور (engine)')
plt.ylabel('انتشار CO2 (out1)')
plt.legend()
plt.show()