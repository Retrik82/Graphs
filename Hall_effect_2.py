import matplotlib.pyplot as plt
import numpy as np

# Ввод данных

x = 4.3, 7.8, 13.2, 17.1, 21.4
y = 0.43, 0.40, 0.44, 0.43, 0.43

# Преобразуем в массивы numpy для удобства
x = np.array(x)
y = np.array(y)

x_err = 0.68
y_err = 0.05

# Построение графика с погрешностями
plt.figure(figsize=(8,6))
plt.errorbar(x, y, xerr=x_err, yerr=y_err, fmt='s', ecolor='black', capsize=4, label='Экспериментальные данные')

# Линия апроксимации (полиномиальная аппроксимация первой степени - прямая)
coeffs = np.polyfit(x, y, 1)  # коэффициенты линейной аппроксимации
y_fit = np.polyval(coeffs, x)
plt.plot(x, y_fit, 'r-', label='Линейная аппроксимация')

# Настройки графика
plt.title("Зависимость коэффициента Холла от напряжения")
plt.xlabel("Напряжение Холла Uср, мВ")
plt.ylabel("Коэффициент Холла Rxn, м^3/A*c")
plt.grid(which='both', color='gray', linestyle='--', linewidth=0.5)  # сетка
plt.minorticks_on()  # включение малой сетки
plt.legend()

# Увеличение вертикальной шкалы
y_margin = 0.1  # отступ сверху и снизу
plt.ylim(min(y)-y_margin, max(y)+y_margin)

# Показать график
plt.show()
