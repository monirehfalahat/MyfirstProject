import numpy as np
import pandas as pd
import seaborn as sns
from sklearn import linear_model
import sklearn.metrics as sm
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import os

# قدم ۱: خواندن داده‌ها
file_path = 'C:/Users/sadra/Desktop/ailern/co2.csv'
if os.path.exists(file_path):
    df = pd.read_csv(file_path, encoding='utf-8-sig')
    print("فایل با موفقیت خوانده شد!")
    print("ستون‌های دیتافریم:", df.columns.tolist())
    print(df.head())
    print(df.info())
else:
    print(f"خطا: فایل {file_path} یافت نشد!")
    exit()

# قدم ۲: انتخاب سه متغیر مستقل و یک متغیر وابسته
X = df[['engine', 'cylandr', 'fuelcomb']]
y = df['out1']
print("شکل X:", X.shape)
print("شکل y:", y.shape)
print("چند سطر اول X:\n", X.head())

# قدم ۳: تقسیم داده‌ها
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("اندازه داده‌های آموزشی:", X_train.shape, y_train.shape)
print("اندازه داده‌های آزمایشی:", X_test.shape, y_test.shape)

# قدم ۴: آموزش مدل
reg_linear = linear_model.LinearRegression()
reg_linear.fit(X_train, y_train)
print("ضرایب (slopes):", reg_linear.coef_)
print("عرض از مبدأ (intercept):", reg_linear.intercept_)

# قدم ۵: ارزیابی مدل
y_test_pred = reg_linear.predict(X_test)
print("R2 Score:", sm.r2_score(y_test, y_test_pred))
print("Mean Squared Error:", sm.mean_squared_error(y_test, y_test_pred))    #sm برای محاسبه کردن خطا 

# قدم ۶: پیش‌بینی برای مقدار جدید
new_data = pd.DataFrame([[1.36, 4, 8.0]], columns=['engine', 'cylandr', 'fuelcomb'])
co2 = reg_linear.predict(new_data)
print("پیش‌بینی انتشار CO2 برای engine=1.36, cylandr=4, fuelcomb=8.0:", co2[0])

# قدم ۷: تجسم داده‌ها
plt.scatter(X['fuelcomb'], y, color='blue', label='داده‌های واقعی')
plt.scatter(X['fuelcomb'], reg_linear.predict(X), color='red', label='پیش‌بینی‌ها', alpha=0.5)
plt.xlabel('مصرف سوخت (لیتر/100 کیلومتر)')
plt.ylabel('انتشار CO2 (گرم/کیلومتر)')
plt.title('رگرسیون خطی چندگانه: مصرف سوخت در مقابل CO2')
plt.legend()
plt.show()

# چاپ اهمیت ویژگی‌ها
print("اهمیت ویژگی‌ها (ضرایب):")
for feature, coef in zip(['engine', 'cylandr', 'fuelcomb'], reg_linear.coef_):
    print(f"{feature}: {coef}")



    #