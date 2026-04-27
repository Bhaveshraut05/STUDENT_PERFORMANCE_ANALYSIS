# ================================================================
# generate_dataset.py
# Project: Student Performance Analysis
# Author: Bhavesh Raut
#
# Generates a realistic student dataset with marks, study hours,
# attendance, and other factors.
#
# Patterns I built in intentionally:
#   - Study hours have a strong (but not perfect) correlation with marks
#   - Attendance affects performance moderately
#   - Sleep hours show a curve - too little AND too much hurts
#   - Some subject-level variation (Maths is harder for most)
#   - Gender distribution is roughly equal, small difference in subjects
#   - Some "outlier" students who study little but score high (natural talent)
#     and some who study a lot but still struggle (test anxiety, etc.)
# ================================================================

import pandas as pd
import numpy as np
import os

np.random.seed(7)   # keeping 7 for luck

N = 200   # 200 students - realistic for a single college class batch

BASE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(BASE, '..', 'data', 'student_performance.csv')
os.makedirs(os.path.dirname(OUT), exist_ok=True)


# ----------------------------------------------------------------
# Helper
# ----------------------------------------------------------------
def clip_marks(arr):
    return np.clip(arr, 0, 100).round(1)


# ----------------------------------------------------------------
# Student demographics
# ----------------------------------------------------------------
student_ids = [f'S{str(i).zfill(3)}' for i in range(1, N+1)]

gender = np.random.choice(['Male', 'Female'], N, p=[0.52, 0.48])

# Stream/branch - realistic mix for an engineering college
stream = np.random.choice(
    ['Computer Science', 'Electronics', 'Mechanical', 'Civil'],
    N, p=[0.35, 0.25, 0.22, 0.18]
)

# Family income bracket (affects tuition, stress, etc.)
income = np.random.choice(
    ['Low', 'Middle', 'High'], N, p=[0.25, 0.55, 0.20]
)

# Parents education
parent_edu = np.random.choice(
    ['Below 10th', 'HSC', 'Graduate', 'Post-Graduate'],
    N, p=[0.15, 0.25, 0.40, 0.20]
)


# ----------------------------------------------------------------
# Behavioral features
# ----------------------------------------------------------------
# Study hours per day (0.5 to 10, most between 2 and 6)
study_hours = np.clip(np.random.normal(4.2, 1.8, N), 0.5, 10.0).round(1)

# Attendance % (some students barely come, most are 65-95%)
attendance = np.clip(np.random.normal(76, 14, N), 30, 100).round(1)

# Sleep hours (6-9 is healthy range)
sleep_hours = np.clip(np.random.normal(6.8, 1.1, N), 4.0, 10.0).round(1)

# Hours on social media / phone per day
social_media_hrs = np.clip(np.random.normal(3.1, 1.5, N), 0.0, 8.0).round(1)

# Part-time job? (some students work to support studies)
part_time_job = np.random.choice([0, 1], N, p=[0.72, 0.28])

# Extra coaching / tuition?
has_coaching = np.random.choice([0, 1], N, p=[0.55, 0.45])

# Transport time to college (minutes)
commute_time = np.random.choice([15, 30, 45, 60, 90, 120], N,
                                 p=[0.20, 0.30, 0.20, 0.15, 0.10, 0.05])


# ----------------------------------------------------------------
# Generate marks (this is the interesting part)
# Core formula: marks are influenced by study hours, attendance,
# sleep, and a natural ability component. Not perfectly correlated.
# ----------------------------------------------------------------

# "Base ability" - natural aptitude, varies student to student
base_ability = np.random.normal(60, 12, N)

# Study hours contribution (strong but with diminishing returns)
study_contribution = 4.5 * study_hours - 0.18 * study_hours**2

# Attendance contribution (linear, moderate)
attendance_contribution = 0.15 * (attendance - 70)

# Sleep effect: optimal around 7-8 hrs, bad at extremes
sleep_effect = -2.5 * (sleep_hours - 7.5)**2 + 3

# Social media negative effect
social_effect = -1.2 * social_media_hrs

# Coaching positive effect
coaching_effect = np.where(has_coaching == 1,
                           np.random.normal(3.5, 1.5, N), 0)

# Part-time job mild negative (less time to study)
job_effect = np.where(part_time_job == 1,
                      np.random.normal(-3.0, 2.0, N), 0)

# Total "score potential"
raw_score = (base_ability + study_contribution + attendance_contribution
             + sleep_effect + social_effect + coaching_effect + job_effect
             + np.random.normal(0, 5, N))   # random noise


# ---- Individual subject marks ----
# Each subject has slight variation from the overall score
# Maths is harder (scaled down a bit), English is easier

def subject_marks(raw, scale=1.0, shift=0.0, noise_std=7):
    return clip_marks(raw * scale + shift + np.random.normal(0, noise_std, N))

maths_marks   = subject_marks(raw_score, scale=0.88, shift=-5,   noise_std=8)
science_marks = subject_marks(raw_score, scale=0.93, shift=-2,   noise_std=7)
english_marks = subject_marks(raw_score, scale=0.95, shift=+3,   noise_std=6)
history_marks = subject_marks(raw_score, scale=0.92, shift=+1,   noise_std=7)
computer_marks= subject_marks(raw_score, scale=0.96, shift=+2,   noise_std=6)

# Average marks
avg_marks = ((maths_marks + science_marks + english_marks
              + history_marks + computer_marks) / 5).round(1)

# Grade based on average
def assign_grade(marks):
    if marks >= 90:  return 'A+'
    elif marks >= 80: return 'A'
    elif marks >= 70: return 'B+'
    elif marks >= 60: return 'B'
    elif marks >= 50: return 'C'
    elif marks >= 40: return 'D'
    else:             return 'F'

grade = [assign_grade(m) for m in avg_marks]

# Pass / Fail (passing is 40+ average AND no subject below 35)
min_marks = np.minimum.reduce([maths_marks, science_marks,
                                english_marks, history_marks, computer_marks])
result = np.where((avg_marks >= 40) & (min_marks >= 35), 'Pass', 'Fail')


# ----------------------------------------------------------------
# Build DataFrame
# ----------------------------------------------------------------
df = pd.DataFrame({
    'student_id':         student_ids,
    'gender':             gender,
    'stream':             stream,
    'family_income':      income,
    'parent_education':   parent_edu,
    'study_hours_per_day':study_hours,
    'attendance_pct':     attendance,
    'sleep_hours':        sleep_hours,
    'social_media_hrs':   social_media_hrs,
    'part_time_job':      part_time_job,
    'has_coaching':       has_coaching,
    'commute_time_min':   commute_time,
    'maths_marks':        maths_marks,
    'science_marks':      science_marks,
    'english_marks':      english_marks,
    'history_marks':      history_marks,
    'computer_marks':     computer_marks,
    'avg_marks':          avg_marks,
    'grade':              grade,
    'result':             result,
})

df.to_csv(OUT, index=False)
print(f"Dataset saved: {OUT}")
print(f"Shape: {df.shape}")
print(f"\nGrade distribution:\n{df['grade'].value_counts()}")
print(f"\nPass/Fail:\n{df['result'].value_counts()}")
print(f"\nAvg marks summary:\n{df['avg_marks'].describe().round(2)}")
