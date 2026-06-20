import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

def f(x):
    return np.exp(x**2)

a, b = 0.0, 1.0

exact, _ = quad(f, a, b)
print("=" * 70)
print("انتگرال‌گیری عددی از تابع f(x) = exp(x^2) در بازه [0, 1]")
print("=" * 70)
print(f"مقدار مرجع (از SciPy) : {exact:.15f}\n")

def trapezoidal(f, a, b, n):
    x = np.linspace(a, b, n + 1)
    h = (b - a) / n
    integral = h * (0.5 * f(x[0]) + 0.5 * f(x[-1]) + np.sum(f(x[1:-1])))
    return integral

n_trap = 100
trap_val = trapezoidal(f, a, b, n_trap)
trap_err = abs(exact - trap_val)

def simpson(f, a, b, n):
    if n % 2 != 0:
        raise ValueError("تعداد زیربازه‌ها در روش سیمسون باید زوج باشد.")
    x = np.linspace(a, b, n + 1)
    h = (b - a) / n
    integral = f(x[0]) + f(x[-1])
    integral += 4 * np.sum(f(x[1:-1:2]))
    integral += 2 * np.sum(f(x[2:-1:2]))
    return (h / 3) * integral

n_simp = 100
simp_val = simpson(f, a, b, n_simp)
simp_err = abs(exact - simp_val)

def gauss_legendre(f, a, b, n):
    nodes, weights = leggauss(n)
    x_mapped = 0.5 * (b - a) * nodes + 0.5 * (b + a)
    return 0.5 * (b - a) * np.sum(weights * f(x_mapped))

n_gauss = 5
gauss_val = gauss_legendre(f, a, b, n_gauss)
gauss_err = abs(exact - gauss_val)


print("┌─────────────────────┬─────────────────────────┬─────────────────────┐")
print("│ روش انتگرال‌گیری    │ مقدار محاسبه‌شده        │ خطای مطلق           │")
print("├─────────────────────┼─────────────────────────┼─────────────────────┤")
print(f"│ ذوزنقه (n=100)      │ {trap_val:.12f}    │ {trap_err:.2e}      │")
print(f"│ سیمسون (n=100)      │ {simp_val:.12f}    │ {simp_err:.2e}      │")
print(f"│ گاوس-لژاندر (5 نقطه)│ {gauss_val:.12f}    │ {gauss_err:.2e}      │")
print("└─────────────────────┴─────────────────────────┴─────────────────────┘")


print(f"""
- روش ذوزنقه‌ای با ۱۰۰ زیربازه مقدار {trap_val:.10f} را با خطای {trap_err:.2e} می‌دهد.
  این روش به دلیل خمیدگی تابع، همگرایی کندی دارد.

- روش سیمسون با ۱۰۰ زیربازه مقدار {simp_val:.10f} را با خطای {simp_err:.2e} تولید می‌کند.
  برای تعداد زیربازه‌های یکسان، دقت آن بسیار بیشتر از روش ذوزنقه‌ای است،
  زیرا سیمسون چندجمله‌ای‌های درجه دو را دقیقاً انتگرال‌گیری می‌کند.

- انتگرال‌گیری گاوس-لژاندر با تنها {n_gauss} نقطه، مقدار {gauss_val:.10f} و خطای {gauss_err:.2e} را می‌دهد.
  این دقت شگفت‌آور است. روش گاوسی با انتخاب بهینه‌ی نقاط و وزن‌ها،
  برای توابع هموار مانند exp(x^2) با تعداد بسیار کمی محاسبه‌ی تابع، دقت بالایی ارائه می‌دهد.

نتیجه‌گیری:
برای این تابع هموار و خوش‌رفتار، روش سیمسون و روش گاوسی هر دو به طور قابل‌توجهی
از روش ذوزنقه‌ای بهتر عمل می‌کنند. روش گاوسی کارآمدترین است و با تنها {n_gauss} ارزیابی تابع،
دقتی در حد (و حتی بهتر از) روش سیمسون با ۱۰۰ زیربازه ارائه می‌دهد.
""")