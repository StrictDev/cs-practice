import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# TASK-01

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(days, visitors)
ax.set_xlabel('День недели')
ax.set_ylabel('Посетители, чел.')
ax.set_title('Посещения библиотеки за неделю')
fig.savefig(charts / '01_library.png')

# TASK-02

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 8))
bars = ax.bar(courses, students)
ax.bar_label(bars)
ax.set_ylim(0, 40)
ax.set_xlabel('Факультатив')
ax.set_ylabel('Студенты, чел.')
ax.set_title('Запись на факультативы')
fig.savefig(charts / '02_courses.png')

# TASK-03
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, ax = plt.subplots(figsize=(8, 8))
ax.hist(travel_minutes, 6)
ax.set_xlabel('Время, мин')
ax.set_ylabel('Число студентов')
ax.set_title('Время на дорогу до университета')
fig.savefig(charts / '03_travel_time.png')

plt.show()