import matplotlib.pyplot as plt
import numpy as np

# Ввод данных
x = 50.0, 100.0, 150.0, 200.0, 250.0
y = 4.3, 7.8, 13.2, 17.1, 21.4

# Преобразуем в массивы numpy для удобства
x = np.array(x)
y = np.array(y)

x_err = 17  # погрешность по x (мкА)
y_err = 0.68   # погрешность по y (мВ)

# Построение графика с погрешностями
plt.figure(figsize=(8,6))
plt.errorbar(x, y, xerr=x_err, yerr=y_err, fmt='s', ecolor='black', capsize=4, label='Экспериментальные данные')

# Линия апроксимации (полиномиальная аппроксимация первой степени - прямая)
coeffs = np.polyfit(x, y, 1)  # коэффициенты линейной аппроксимации
y_fit = np.polyval(coeffs, x)
plt.plot(x, y_fit, 'r-', label='Линейная аппроксимация')

# Настройки графика
plt.title("Зависимость напряжения Холла от тока")
plt.xlabel("Сила тока I, мкА")
plt.ylabel("Напряжение Холла Uср, мВ")
plt.grid(which='both', color='gray', linestyle='--', linewidth=0.5)  # сетка
plt.minorticks_on()  # включение малой сетки
plt.legend()

# Показать график
plt.show()
