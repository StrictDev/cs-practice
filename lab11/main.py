import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("lab11/charts")
charts.mkdir(exist_ok=True)

# TASK-01
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(days, visitors)
ax.set_xlabel('День недели')
ax.set_ylabel('Посетители, чел.')
ax.set_title('Посещения библиотеки за неделю')
fig.savefig(charts / '01_library.png')

# TASK-02
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 6))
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

fig, ax = plt.subplots(figsize=(8, 6))
ax.hist(travel_minutes, 6)
ax.set_xlabel('Время, мин')
ax.set_ylabel('Число студентов')
ax.set_title('Время на дорогу до университета')
fig.savefig(charts / '03_travel_time.png')

# TASK-04
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(study_hours, test_score, s=70, alpha=0.7)
ax.set_xlabel('Подготовка, часы')
ax.set_ylabel('Баллы')
ax.set_title('Подготовка и результат теста')
fig.savefig(charts / '04_study_score.png')

# TASK-05
fig, ax = plt.subplots(1, 2, figsize=(12, 4))

ax1 = ax[0]
ax1.plot(days, visitors)
ax1.set_xlabel('День недели')
ax1.set_ylabel('Посетители, чел.')
ax1.set_title('Посещения библиотеки за неделю')

ax2 = ax[1]
bars = ax2.bar(courses, students)
ax2.bar_label(bars)
ax2.set_ylim(0, 40)
ax2.set_xlabel('Факультатив')
ax2.set_ylabel('Студенты, чел.')
ax2.set_title('Запись на факультативы')

fig.suptitle('Данные студенческого кампуса')
fig.savefig(charts / '05_two_panels.png')

plt.show()