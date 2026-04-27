# ================================================================
# analysis.py
# Project: Student Performance Analysis
# Author: Bhavesh Raut
#
# Full EDA script. Sections:
#   1. Load & first look
#   2. Basic statistics
#   3. Subject-wise analysis
#   4. Study hours vs marks
#   5. Attendance vs marks
#   6. Gender comparison
#   7. Stream/branch comparison
#   8. Correlation heatmap
#   9. Grade distribution
#   10. Key observations printed at the end
#
# Run from project root: python scripts/analysis.py
# Charts saved to: outputs/
# ================================================================

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
sns = None
import warnings
import os

warnings.filterwarnings('ignore')

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data', 'student_performance.csv')
OUT  = os.path.join(BASE, '..', 'outputs')
os.makedirs(OUT, exist_ok=True)

# ----------------------------------------------------------------
# Style settings - keeping it clean but not over-styled
# ----------------------------------------------------------------
plt.rcParams.update({
    'figure.facecolor': 'white',
    'axes.facecolor':   '#f9f9f9',
    'axes.grid':        True,
    'grid.color':       '#e5e5e5',
    'grid.linewidth':   0.6,
    'font.size':        10,
    'axes.titlesize':   11,
    'axes.titleweight': 'bold',
    'axes.spines.top':  False,
    'axes.spines.right':False,
})

# A few consistent colors I used throughout
MALE_CLR   = '#1976D2'
FEMALE_CLR = '#E91E8C'
PASS_CLR   = '#43A047'
FAIL_CLR   = '#E53935'
BASE_CLR   = '#5C6BC0'

SUBJECT_COLORS = ['#E53935', '#8E24AA', '#1E88E5', '#43A047', '#FB8C00']
SUBJECTS = ['maths_marks', 'science_marks', 'english_marks',
            'history_marks', 'computer_marks']
SUBJECT_NAMES = ['Maths', 'Science', 'English', 'History', 'Computer']


# ================================================================
# STEP 1 — Load and first look
# ================================================================
print("=" * 60)
print("  STEP 1: Loading dataset")
print("=" * 60)

df = pd.read_csv(DATA)
print(f"\nShape: {df.shape}")
print(f"\nFirst 5 rows:")
print(df.head())
print(f"\nData types:\n{df.dtypes}")
print(f"\nMissing values:\n{df.isnull().sum()}")


# ================================================================
# STEP 2 — Basic statistics
# ================================================================
print("\n" + "=" * 60)
print("  STEP 2: Basic Statistics")
print("=" * 60)

print(f"\nGender breakdown:")
print(df['gender'].value_counts())

print(f"\nStream breakdown:")
print(df['stream'].value_counts())

print(f"\nGrade distribution:")
print(df['grade'].value_counts().sort_index())

print(f"\nPass/Fail:")
print(df['result'].value_counts())

print(f"\nNumerical summary:")
num_cols = ['study_hours_per_day', 'attendance_pct', 'avg_marks',
            'sleep_hours', 'social_media_hrs']
print(df[num_cols].describe().round(2))


# ================================================================
# CHART 1 — Overview dashboard (2x3 grid)
# ================================================================
print("\n[Generating Chart 1: Overview Dashboard...]")

fig = plt.figure(figsize=(15, 10))
fig.suptitle('Student Performance Analysis — Overview', fontsize=14,
             fontweight='bold', y=1.01)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

# 1a: Grade distribution
ax1 = fig.add_subplot(gs[0, 0])
grade_order = ['A+', 'A', 'B+', 'B', 'C', 'D', 'F']
grade_counts = df['grade'].value_counts().reindex(grade_order).fillna(0)
bar_colors = ['#1B5E20','#388E3C','#66BB6A','#AED581',
              '#FFF176','#FFB74D','#E53935']
bars = ax1.bar(grade_order, grade_counts, color=bar_colors, edgecolor='white', width=0.6)
ax1.set_title('Grade Distribution')
ax1.set_xlabel('Grade')
ax1.set_ylabel('No. of Students')
for bar, val in zip(bars, grade_counts):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             str(int(val)), ha='center', fontsize=9)

# 1b: Pass / Fail pie
ax2 = fig.add_subplot(gs[0, 1])
pass_fail = df['result'].value_counts()
ax2.pie(pass_fail, labels=pass_fail.index, autopct='%1.1f%%',
        colors=[PASS_CLR, FAIL_CLR], startangle=90,
        wedgeprops={'edgecolor': 'white', 'linewidth': 2})
ax2.set_title('Pass / Fail Split')

# 1c: Average marks histogram
ax3 = fig.add_subplot(gs[0, 2])
ax3.hist(df['avg_marks'], bins=20, color=BASE_CLR, edgecolor='white',
         alpha=0.85)
ax3.axvline(df['avg_marks'].mean(), color='red', linestyle='--',
            linewidth=1.5, label=f"Mean: {df['avg_marks'].mean():.1f}")
ax3.axvline(df['avg_marks'].median(), color='orange', linestyle='--',
            linewidth=1.5, label=f"Median: {df['avg_marks'].median():.1f}")
ax3.set_title('Distribution of Average Marks')
ax3.set_xlabel('Marks')
ax3.set_ylabel('Frequency')
ax3.legend(fontsize=8.5)

# 1d: Gender breakdown
ax4 = fig.add_subplot(gs[1, 0])
gender_counts = df['gender'].value_counts()
ax4.bar(gender_counts.index, gender_counts,
        color=[MALE_CLR, FEMALE_CLR], edgecolor='white', width=0.4)
ax4.set_title('Gender Distribution')
ax4.set_ylabel('Count')
for i, v in enumerate(gender_counts):
    ax4.text(i, v + 0.5, str(v), ha='center', fontweight='bold')

# 1e: Stream distribution
ax5 = fig.add_subplot(gs[1, 1])
stream_counts = df['stream'].value_counts()
ax5.barh(stream_counts.index, stream_counts,
         color=SUBJECT_COLORS[:len(stream_counts)], edgecolor='white')
ax5.set_title('Students by Stream')
ax5.set_xlabel('Count')
for i, v in enumerate(stream_counts):
    ax5.text(v + 0.5, i, str(v), va='center', fontsize=9)

# 1f: Study hours distribution
ax6 = fig.add_subplot(gs[1, 2])
ax6.hist(df['study_hours_per_day'], bins=18, color='#26C6DA',
         edgecolor='white', alpha=0.85)
ax6.axvline(df['study_hours_per_day'].mean(), color='red', linestyle='--',
            linewidth=1.5,
            label=f"Mean: {df['study_hours_per_day'].mean():.1f}h")
ax6.set_title('Study Hours per Day')
ax6.set_xlabel('Hours')
ax6.set_ylabel('Frequency')
ax6.legend(fontsize=8.5)

plt.savefig(os.path.join(OUT, 'chart1_overview.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved: chart1_overview.png")


# ================================================================
# CHART 2 — Subject-wise performance
# ================================================================
print("[Generating Chart 2: Subject-wise Analysis...]")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Subject-wise Performance Analysis', fontsize=13,
             fontweight='bold')

# 2a: Box plot for each subject
subject_data = [df[s] for s in SUBJECTS]
bp = axes[0].boxplot(subject_data, labels=SUBJECT_NAMES, patch_artist=True,
                     medianprops={'color': 'black', 'linewidth': 2})
for patch, color in zip(bp['boxes'], SUBJECT_COLORS):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
axes[0].set_title('Marks Distribution by Subject (Box Plot)')
axes[0].set_ylabel('Marks')
axes[0].set_xlabel('Subject')

# 2b: Subject average bars with error bars
subject_means = [df[s].mean() for s in SUBJECTS]
subject_stds  = [df[s].std()  for s in SUBJECTS]
bars = axes[1].bar(SUBJECT_NAMES, subject_means,
                   color=SUBJECT_COLORS, edgecolor='white',
                   yerr=subject_stds, capsize=5, alpha=0.85,
                   error_kw={'linewidth': 1.5})
axes[1].set_title('Average Marks ± Std Dev by Subject')
axes[1].set_ylabel('Average Marks')
axes[1].set_ylim(0, 105)
for bar, mean_val in zip(bars, subject_means):
    axes[1].text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 3.5,
                 f'{mean_val:.1f}', ha='center', fontsize=9.5,
                 fontweight='bold')

# Print subject means
print(f"\n  Subject averages:")
for name, mean in zip(SUBJECT_NAMES, subject_means):
    print(f"    {name:<12}: {mean:.2f}")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart2_subjects.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved: chart2_subjects.png")


# ================================================================
# CHART 3 — Study hours vs marks (key relationship)
# ================================================================
print("[Generating Chart 3: Study Hours vs Marks...]")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Study Hours vs Academic Performance', fontsize=13,
             fontweight='bold')

# 3a: Scatter with trendline
colors_scatter = df['result'].map({'Pass': PASS_CLR, 'Fail': FAIL_CLR})
sc = axes[0].scatter(df['study_hours_per_day'], df['avg_marks'],
                     c=colors_scatter, alpha=0.65, s=45, edgecolors='white',
                     linewidth=0.5)
# Add trendline
z = np.polyfit(df['study_hours_per_day'], df['avg_marks'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['study_hours_per_day'].min(),
                     df['study_hours_per_day'].max(), 100)
axes[0].plot(x_line, p(x_line), color='black', linewidth=1.8,
             linestyle='--', label=f'Trend line')

# Correlation value
corr = df['study_hours_per_day'].corr(df['avg_marks'])
axes[0].set_title(f'Study Hours vs Average Marks\n(Pearson r = {corr:.3f})')
axes[0].set_xlabel('Study Hours per Day')
axes[0].set_ylabel('Average Marks')
# Manual legend
from matplotlib.patches import Patch
legend_els = [Patch(color=PASS_CLR, label='Pass'),
              Patch(color=FAIL_CLR, label='Fail')]
axes[0].legend(handles=legend_els, fontsize=9)

# 3b: Binned study hours — avg marks per group
bins  = [0, 2, 3, 4, 5, 6, 7, 11]
labels_bin = ['<2h', '2-3h', '3-4h', '4-5h', '5-6h', '6-7h', '>7h']
df['study_group'] = pd.cut(df['study_hours_per_day'], bins=bins,
                            labels=labels_bin, right=False)
grp_means = df.groupby('study_group', observed=True)['avg_marks'].mean()
grp_counts = df.groupby('study_group', observed=True).size()

bars = axes[1].bar(grp_means.index, grp_means.values,
                   color=BASE_CLR, edgecolor='white', alpha=0.85)
axes[1].set_title('Average Marks by Study Hours Bucket')
axes[1].set_xlabel('Study Hours per Day')
axes[1].set_ylabel('Average Marks')
# Label bars with both average and count
for bar, mean_val, count in zip(bars, grp_means, grp_counts):
    axes[1].text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 0.8,
                 f'{mean_val:.1f}\n(n={count})', ha='center', fontsize=8.5)

print(f"\n  Correlation (study hours vs avg marks): {corr:.3f}")
print(f"  Average marks by study group:")
for group, val in grp_means.items():
    print(f"    {group}: {val:.1f}")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart3_study_vs_marks.png'), dpi=150,
            bbox_inches='tight')
plt.close()
print("  Saved: chart3_study_vs_marks.png")


# ================================================================
# CHART 4 — Attendance vs marks
# ================================================================
print("[Generating Chart 4: Attendance vs Marks...]")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Attendance vs Academic Performance', fontsize=13,
             fontweight='bold')

# 4a: Scatter
att_corr = df['attendance_pct'].corr(df['avg_marks'])
axes[0].scatter(df['attendance_pct'], df['avg_marks'],
                color=BASE_CLR, alpha=0.55, s=40, edgecolors='white',
                linewidth=0.4)
z2 = np.polyfit(df['attendance_pct'], df['avg_marks'], 1)
p2 = np.poly1d(z2)
x2 = np.linspace(df['attendance_pct'].min(), df['attendance_pct'].max(), 100)
axes[0].plot(x2, p2(x2), color='crimson', linewidth=2, linestyle='--')
axes[0].axvline(75, color='orange', linewidth=1.5, linestyle=':',
                label='75% threshold (minimum)')
axes[0].set_title(f'Attendance % vs Average Marks\n(r = {att_corr:.3f})')
axes[0].set_xlabel('Attendance %')
axes[0].set_ylabel('Average Marks')
axes[0].legend(fontsize=9)

# 4b: Below 75% vs above 75% average marks
below_75 = df[df['attendance_pct'] < 75]['avg_marks']
above_75  = df[df['attendance_pct'] >= 75]['avg_marks']
axes[1].boxplot([below_75, above_75],
                labels=[f'< 75%\n(n={len(below_75)})',
                        f'≥ 75%\n(n={len(above_75)})'],
                patch_artist=True,
                boxprops={'facecolor': '#EF9A9A', 'alpha': 0.7},
                medianprops={'color': 'black', 'linewidth': 2})
axes[1].set_title('Marks: Low vs High Attendance')
axes[1].set_ylabel('Average Marks')

below_mean = below_75.mean()
above_mean = above_75.mean()
print(f"\n  Correlation (attendance vs avg marks): {att_corr:.3f}")
print(f"  Avg marks < 75% attendance:  {below_mean:.2f}")
print(f"  Avg marks >= 75% attendance: {above_mean:.2f}")
print(f"  Difference: {above_mean - below_mean:.2f} marks")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart4_attendance_vs_marks.png'), dpi=150,
            bbox_inches='tight')
plt.close()
print("  Saved: chart4_attendance_vs_marks.png")


# ================================================================
# CHART 5 — Gender analysis
# ================================================================
print("[Generating Chart 5: Gender Analysis...]")

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle('Gender-wise Performance Comparison', fontsize=13,
             fontweight='bold')

# 5a: Avg marks by gender
gender_avgs = df.groupby('gender')['avg_marks'].mean()
bars = axes[0].bar(gender_avgs.index, gender_avgs.values,
                   color=[MALE_CLR, FEMALE_CLR], edgecolor='white',
                   width=0.4, alpha=0.85)
axes[0].set_title('Average Marks by Gender')
axes[0].set_ylabel('Average Marks')
axes[0].set_ylim(55, 75)
for bar, val in zip(bars, gender_avgs):
    axes[0].text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 0.3,
                 f'{val:.2f}', ha='center', fontweight='bold')

# 5b: Subject-wise by gender
gender_subject = df.groupby('gender')[SUBJECTS].mean()
x     = np.arange(len(SUBJECT_NAMES))
width = 0.35
genders_list = gender_subject.index.tolist()
color_list = [MALE_CLR, FEMALE_CLR]
for i, (g, clr) in enumerate(zip(genders_list, color_list)):
    axes[1].bar(x + i*width - width/2, gender_subject.loc[g],
                width, label=g, color=clr, alpha=0.8, edgecolor='white')
axes[1].set_xticks(x)
axes[1].set_xticklabels(SUBJECT_NAMES, rotation=15, ha='right')
axes[1].set_title('Subject-wise Marks by Gender')
axes[1].set_ylabel('Average Marks')
axes[1].legend()

# 5c: Pass rate by gender
pass_rate = df.groupby('gender')['result'].apply(
    lambda x: (x == 'Pass').mean() * 100
)
bars3 = axes[2].bar(pass_rate.index, pass_rate.values,
                    color=[MALE_CLR, FEMALE_CLR], edgecolor='white',
                    width=0.4, alpha=0.85)
axes[2].set_title('Pass Rate by Gender')
axes[2].set_ylabel('Pass %')
axes[2].set_ylim(80, 100)
for bar, val in zip(bars3, pass_rate):
    axes[2].text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 0.3,
                 f'{val:.1f}%', ha='center', fontweight='bold')

print(f"\n  Gender averages:")
print(f"    Male avg marks:   {gender_avgs.get('Male', 0):.2f}")
print(f"    Female avg marks: {gender_avgs.get('Female', 0):.2f}")
print(f"  Pass rates:")
for g, r in pass_rate.items():
    print(f"    {g}: {r:.1f}%")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart5_gender_analysis.png'), dpi=150,
            bbox_inches='tight')
plt.close()
print("  Saved: chart5_gender_analysis.png")


# ================================================================
# CHART 6 — Lifestyle factors
# ================================================================
print("[Generating Chart 6: Lifestyle Factors...]")

fig, axes = plt.subplots(2, 2, figsize=(13, 10))
fig.suptitle('Lifestyle Factors vs Performance', fontsize=13,
             fontweight='bold')

# 6a: Sleep hours vs avg marks
sleep_corr = df['sleep_hours'].corr(df['avg_marks'])
axes[0,0].scatter(df['sleep_hours'], df['avg_marks'],
                  color='#7B1FA2', alpha=0.55, s=40, edgecolors='white')
z3 = np.polyfit(df['sleep_hours'], df['avg_marks'], 2)  # quadratic fit
p3 = np.poly1d(z3)
x3 = np.linspace(df['sleep_hours'].min(), df['sleep_hours'].max(), 100)
axes[0,0].plot(x3, p3(x3), color='black', linewidth=2, linestyle='--')
axes[0,0].set_title(f'Sleep Hours vs Marks (r = {sleep_corr:.3f})')
axes[0,0].set_xlabel('Sleep Hours per Day')
axes[0,0].set_ylabel('Average Marks')

# 6b: Social media vs marks
social_corr = df['social_media_hrs'].corr(df['avg_marks'])
axes[0,1].scatter(df['social_media_hrs'], df['avg_marks'],
                  color='#F57C00', alpha=0.55, s=40, edgecolors='white')
z4 = np.polyfit(df['social_media_hrs'], df['avg_marks'], 1)
p4 = np.poly1d(z4)
x4 = np.linspace(df['social_media_hrs'].min(), df['social_media_hrs'].max(), 100)
axes[0,1].plot(x4, p4(x4), color='crimson', linewidth=2, linestyle='--')
axes[0,1].set_title(f'Social Media Hours vs Marks (r = {social_corr:.3f})')
axes[0,1].set_xlabel('Social Media Hours per Day')
axes[0,1].set_ylabel('Average Marks')

# 6c: Coaching vs no coaching
coaching_data = [df[df['has_coaching']==0]['avg_marks'],
                 df[df['has_coaching']==1]['avg_marks']]
coaching_n    = [len(d) for d in coaching_data]
bp = axes[1,0].boxplot(coaching_data,
                        labels=[f'No Coaching\n(n={coaching_n[0]})',
                                f'Has Coaching\n(n={coaching_n[1]})'],
                        patch_artist=True,
                        boxprops={'alpha': 0.7},
                        medianprops={'color': 'black', 'linewidth': 2})
for patch, clr in zip(bp['boxes'], ['#E57373', '#66BB6A']):
    patch.set_facecolor(clr)
axes[1,0].set_title('Marks: With vs Without Coaching')
axes[1,0].set_ylabel('Average Marks')

# 6d: Part-time job impact
job_data = [df[df['part_time_job']==0]['avg_marks'],
            df[df['part_time_job']==1]['avg_marks']]
job_n    = [len(d) for d in job_data]
bp2 = axes[1,1].boxplot(job_data,
                         labels=[f'No Job\n(n={job_n[0]})',
                                 f'Part-time Job\n(n={job_n[1]})'],
                         patch_artist=True,
                         boxprops={'alpha': 0.7},
                         medianprops={'color': 'black', 'linewidth': 2})
for patch, clr in zip(bp2['boxes'], ['#64B5F6', '#FFB74D']):
    patch.set_facecolor(clr)
axes[1,1].set_title('Marks: Job vs No Job')
axes[1,1].set_ylabel('Average Marks')

print(f"\n  Correlations with avg marks:")
print(f"    Sleep hours:    {sleep_corr:.3f}")
print(f"    Social media:   {social_corr:.3f}")
print(f"  Coaching - avg marks:  {coaching_data[1].mean():.2f} vs {coaching_data[0].mean():.2f} (no coaching)")
print(f"  Part-time job - avg marks: {job_data[1].mean():.2f} vs {job_data[0].mean():.2f} (no job)")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart6_lifestyle.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved: chart6_lifestyle.png")


# ================================================================
# CHART 7 — Correlation heatmap
# ================================================================
print("[Generating Chart 7: Correlation Heatmap...]")

fig, ax = plt.subplots(figsize=(10, 8))

num_features = [
    'study_hours_per_day', 'attendance_pct', 'sleep_hours',
    'social_media_hrs', 'commute_time_min',
    'maths_marks', 'science_marks', 'english_marks',
    'history_marks', 'computer_marks', 'avg_marks'
]
corr_matrix = df[num_features].corr()

# Rename for display
display_names = {
    'study_hours_per_day': 'Study Hrs',
    'attendance_pct':      'Attendance',
    'sleep_hours':         'Sleep Hrs',
    'social_media_hrs':    'Social Media',
    'commute_time_min':    'Commute Time',
    'maths_marks':         'Maths',
    'science_marks':       'Science',
    'english_marks':       'English',
    'history_marks':       'History',
    'computer_marks':      'Computer',
    'avg_marks':           'Avg Marks',
}
corr_matrix = corr_matrix.rename(index=display_names, columns=display_names)
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
if sns:
    sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f',
                cmap='RdYlGn', center=0, vmin=-1, vmax=1,
                linewidths=0.5, ax=ax,
                annot_kws={'size': 8.5})
else:
    ax.text(0.5, 0.5, 'Seaborn not available', ha='center', va='center', fontsize=14, transform=ax.transAxes)
ax.set_title('Correlation Heatmap — Numerical Features', fontsize=12,
             fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart7_correlation.png'), dpi=150,
            bbox_inches='tight')
plt.close()
print("  Saved: chart7_correlation.png")


# ================================================================
# CHART 8 — Stream-wise comparison
# ================================================================
print("[Generating Chart 8: Stream-wise Analysis...]")

stream_stats = df.groupby('stream').agg(
    avg_marks    = ('avg_marks',           'mean'),
    pass_rate    = ('result',              lambda x: (x=='Pass').mean()*100),
    study_hours  = ('study_hours_per_day', 'mean'),
    attendance   = ('attendance_pct',      'mean'),
    count        = ('student_id',          'count')
).reset_index().sort_values('avg_marks', ascending=False)

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Performance by Engineering Stream', fontsize=13,
             fontweight='bold')

stream_colors = ['#1E88E5', '#8E24AA', '#43A047', '#E53935']

# 8a: Avg marks by stream
axes[0].barh(stream_stats['stream'], stream_stats['avg_marks'],
             color=stream_colors, edgecolor='white', alpha=0.85)
axes[0].set_title('Average Marks by Stream')
axes[0].set_xlabel('Average Marks')
for i, row in stream_stats.iterrows():
    idx = stream_stats.index.get_loc(i)
    axes[0].text(row['avg_marks'] + 0.3, idx,
                 f"{row['avg_marks']:.1f} (n={int(row['count'])})",
                 va='center', fontsize=9)

# 8b: Multi-metric comparison (study hours, attendance, pass rate)
x     = np.arange(len(stream_stats))
width = 0.25
axes[1].bar(x - width, stream_stats['study_hours'], width,
            label='Avg Study Hrs', color='#1E88E5', alpha=0.8)
axes[1].bar(x,          stream_stats['attendance'] / 10, width,
            label='Attendance ÷10', color='#43A047', alpha=0.8)
axes[1].bar(x + width,  stream_stats['pass_rate'] / 10, width,
            label='Pass Rate ÷10', color='#FB8C00', alpha=0.8)
axes[1].set_xticks(x)
axes[1].set_xticklabels(stream_stats['stream'], rotation=12, ha='right')
axes[1].set_title('Study Hrs / Attendance / Pass Rate by Stream\n(Attendance & Pass Rate scaled ÷10 for visibility)')
axes[1].legend(fontsize=9)

print(f"\n  Stream comparison:")
for _, row in stream_stats.iterrows():
    print(f"    {row['stream']:<20}: avg={row['avg_marks']:.1f}, "
          f"pass={row['pass_rate']:.1f}%, study={row['study_hours']:.1f}h")

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'chart8_stream.png'), dpi=150,
            bbox_inches='tight')
plt.close()
print("  Saved: chart8_stream.png")


# ================================================================
# STEP 10 — Key observations summary
# ================================================================
print("\n" + "=" * 60)
print("  KEY OBSERVATIONS SUMMARY")
print("=" * 60)

obs = f"""
DATASET: {len(df)} students, {df.shape[1]} features

1. OVERALL PERFORMANCE
   - Mean avg marks: {df['avg_marks'].mean():.2f}
   - Median avg marks: {df['avg_marks'].median():.2f}
   - Pass rate: {(df['result']=='Pass').mean()*100:.1f}%
   - Most common grade: {df['grade'].mode()[0]}

2. STUDY HOURS (correlation with marks = {df['study_hours_per_day'].corr(df['avg_marks']):.3f})
   - Avg study: {df['study_hours_per_day'].mean():.1f}h/day
   - Students studying < 2h/day: {(df['study_hours_per_day']<2).sum()}
   - Students studying > 7h/day: {(df['study_hours_per_day']>7).sum()}

3. ATTENDANCE (correlation with marks = {df['attendance_pct'].corr(df['avg_marks']):.3f})
   - Avg attendance: {df['attendance_pct'].mean():.1f}%
   - Students below 75%: {(df['attendance_pct']<75).sum()}
   - Avg marks (< 75% att): {df[df['attendance_pct']<75]['avg_marks'].mean():.2f}
   - Avg marks (>= 75% att): {df[df['attendance_pct']>=75]['avg_marks'].mean():.2f}

4. SUBJECTS
   - Hardest subject:  Maths (avg = {df['maths_marks'].mean():.2f})
   - Easiest subject:  English (avg = {df['english_marks'].mean():.2f})

5. GENDER
   - Male avg:   {df[df['gender']=='Male']['avg_marks'].mean():.2f}
   - Female avg: {df[df['gender']=='Female']['avg_marks'].mean():.2f}

6. COACHING IMPACT
   - With coaching:    {df[df['has_coaching']==1]['avg_marks'].mean():.2f}
   - Without coaching: {df[df['has_coaching']==0]['avg_marks'].mean():.2f}

7. SOCIAL MEDIA (correlation with marks = {df['social_media_hrs'].corr(df['avg_marks']):.3f})
   - Avg social media: {df['social_media_hrs'].mean():.1f}h/day
"""
print(obs)

# Save observations to text file
with open(os.path.join(OUT, 'key_observations.txt'), 'w') as f:
    f.write(obs)

print(f"\nAll charts saved to: {OUT}/")
print("Analysis complete!")
