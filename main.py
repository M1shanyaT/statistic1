# Вычислите статистики для возраста клиентов банка:
# среднее арифметическое,
# стандартное отклонение,
# минимум,
# персентиль 25,
# персентиль 50,
# персентиль 75,
# максимум.
# Постройте гистограмму плотности распределения возраста клиентов банка и сделайте выводы о распределении данных.

import pandas as pd
import statistics as st
import matplotlib.pyplot as plt

df = pd.read_excel('FPS_hw_1_df_1_bank_customer.xlsx')
print(df.head())

print(st.mean(df['Age']))
print(st.stdev(df['Age']))
print(df['Age'].min())
print(df['Age'].quantile(0.25))
print(df['Age'].quantile(0.50))
print(df['Age'].quantile(0.75))
print(df['Age'].max())

plt.hist(df['Age'], 50)
plt.title('Распределение возраста клиентов банка')
plt.xlabel('Возраст')
plt.show()

# Вывод: Средний возраст клинетов банка 39 лет, основной возраст клинетов находится от 30 до 50 лет
