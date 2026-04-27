# Student Performance Analysis

An exploratory data analysis project on student academic performance.
I looked at how study hours, attendance, sleep, social media usage,
and other factors relate to marks across 5 subjects.

The dataset is simulated but based on patterns from real studies on
student behaviour. I kept it at 200 students — large enough to find
trends, small enough to be a realistic college-level dataset.

---

## Why I built this

I wanted to answer some questions I genuinely had about what actually
predicts academic performance — not just "study more", but which
specific factors matter and how much. Turns out some of the answers
were surprising (attendance correlation was weaker than I expected).

---

## Project Structure

```
student-performance-analysis/
│
├── data/
│   └── student_performance.csv     ← 200 students, 20 columns
│
├── scripts/
│   ├── generate_dataset.py         ← builds the dataset
│   └── analysis.py                 ← full EDA, all 8 charts
│
├── outputs/
│   ├── chart1_overview.png         ← grade dist, pass/fail, histograms
│   ├── chart2_subjects.png         ← subject-wise box plots + avg marks
│   ├── chart3_study_vs_marks.png   ← study hours correlation + buckets
│   ├── chart4_attendance_vs_marks.png
│   ├── chart5_gender_analysis.png
│   ├── chart6_lifestyle.png        ← sleep, social media, coaching, job
│   ├── chart7_correlation.png      ← heatmap of all numerical features
│   ├── chart8_stream.png           ← branch-wise performance
│   └── key_observations.txt
│
├── requirements.txt
└── README.md
```

---

## Dataset

Generated using `scripts/generate_dataset.py`.

200 students, 20 columns.

| Column | Type | Description |
|---|---|---|
| student_id | string | S001 to S200 |
| gender | string | Male / Female |
| stream | string | CS / Electronics / Mechanical / Civil |
| family_income | string | Low / Middle / High |
| parent_education | string | Below 10th to Post-Graduate |
| study_hours_per_day | float | 0.5 to 8.1 hours |
| attendance_pct | float | 30% to 100% |
| sleep_hours | float | 4 to 9.4 hours per night |
| social_media_hrs | float | 0 to 7 hours per day |
| part_time_job | 0/1 | Does student work part-time? |
| has_coaching | 0/1 | Enrolled in external coaching? |
| commute_time_min | int | One-way commute to college |
| maths_marks | float | 0–100 |
| science_marks | float | 0–100 |
| english_marks | float | 0–100 |
| history_marks | float | 0–100 |
| computer_marks | float | 0–100 |
| avg_marks | float | Mean of 5 subjects |
| grade | string | A+ / A / B+ / B / C / D / F |
| result | string | Pass / Fail |

---

## How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Generate dataset
python scripts/generate_dataset.py

# Run full analysis (creates all 8 charts)
python scripts/analysis.py
```

---

## Key Findings

All numbers are from actually running the analysis on the dataset.

### 1. Overall Batch Performance

| Metric | Value |
|---|---|
| Mean average marks | **64.95** |
| Median average marks | 64.50 |
| Pass rate | **87.0%** |
| Most common grade | **B+** (50 students) |
| Students who failed | 26 (13%) |

Distribution of marks is fairly normal (mean ≈ median), with a slight
left skew — a small cluster of students scoring below 40.

---

### 2. Study Hours vs Marks — Positive but Noisy

**Correlation: r = 0.308** (moderate positive)

| Study Hours | Avg Marks |
|---|---|
| < 2 hours/day | 55.1 |
| 2–3 hours | 60.8 |
| 3–4 hours | 64.3 |
| 4–5 hours | 66.2 |
| 5–6 hours | 68.3 |
| 6–7 hours | 71.5 |
| > 7 hours | 74.6 |

Clear upward trend — each extra hour of study is worth roughly
2.5–3 marks on average. But the scatter plot shows a wide spread,
meaning some students who study very little still score high and
some who study a lot still struggle. Study hours are necessary but
not sufficient.

---

### 3. Attendance — Weaker Than Expected

**Correlation: r = 0.002** (nearly zero!)

| Group | Avg Marks |
|---|---|
| Attendance < 75% | 64.56 |
| Attendance ≥ 75% | 65.29 |
| Difference | 0.73 marks |

Honestly this surprised me. Attendance barely correlates with
marks in this dataset. Two possible explanations:
1. Students with low attendance may compensate with more self-study
2. The 75% minimum threshold means even "low" attendance here isn't
   dangerously low for most students

In a real dataset, I'd expect stronger correlation. Worth noting
as a limitation of the simulation.

---

### 4. Subject Difficulty Ranking

| Subject | Average Marks | Std Dev |
|---|---|---|
| Maths | **56.88** | 14.2 |
| Science | 62.98 | 13.8 |
| History | 65.77 | 12.1 |
| English | 69.35 | 11.4 |
| Computer | **69.79** | 11.6 |

**Maths is clearly the hardest** — 12.9 marks below Computer Science
on average, and has the highest variance too. Students who struggle
usually fail Maths first. English and Computer have higher averages
and tighter distributions.

---

### 5. Gender Comparison

| Metric | Male | Female |
|---|---|---|
| Average marks | 64.57 | 65.40 |
| Pass rate | 86.1% | 88.0% |

Very small gap — female students score slightly higher on average
and have a slightly better pass rate, but the difference is not
practically significant (< 1 mark). Would need a statistical test
to confirm whether it's meaningful.

Subject-wise: Female students score slightly higher in English and
History; Male students are marginally ahead in Computer Science
(differences are < 2 marks in all subjects).

---

### 6. Stream (Branch) Comparison

| Stream | Avg Marks | Pass Rate | Avg Study Hrs |
|---|---|---|---|
| Electronics | **68.2** | **93.3%** | 4.3h |
| Computer Science | 64.9 | 90.1% | 4.1h |
| Civil | 63.5 | 82.9% | 4.0h |
| Mechanical | **62.9** | **79.1%** | 3.8h |

Electronics students have the best performance overall.
Mechanical has the highest fail rate (20.9%) and the lowest
average study hours — possibly indicating lower motivation or
a harder practical workload.

---

### 7. Lifestyle Factors

| Factor | Correlation with Marks |
|---|---|
| Social media hours | **-0.121** |
| Sleep hours | +0.290 |

**Sleep matters more than social media.** Sleep shows a clear
quadratic pattern — both too little (< 5h) and too much (> 9h)
correlate with lower marks. The sweet spot appears to be 7–8h.

Social media has a mild negative correlation but it's not as
strong as I expected. Students who use social media 5+ hours/day
average about 5–6 marks lower than those under 2 hours.

**Coaching:** Students with coaching average 65.76 vs 64.32 without
(+1.44 marks). Small but consistent improvement.

**Part-time jobs:** Negligible difference (65.02 vs 64.76 marks).
Working students manage to maintain similar marks — possibly by
being better at time management.

---

### 8. Correlation Heatmap — Notable Patterns

- All 5 subject marks are strongly correlated with each other
  (r = 0.75–0.88) — students who do well in one subject tend
  to do well across the board
- Study hours, sleep, and attendance are positively correlated
  with all subject marks
- Social media hours are negatively (weakly) correlated with most
  subject marks
- Maths has slightly weaker correlation with other subjects compared
  to English/Computer — consistent with it being a distinct skill set

---

## What I Would Improve

If I were extending this project:
- Build a simple regression model to predict marks from the features
- Add text data — teacher comments, feedback (NLP analysis)
- A time series component — term 1 vs term 2 vs final performance
- Statistical significance tests on gender and stream differences
- Family income analysis in more depth (it's in the dataset but
  I didn't plot it separately)

---

## Assumptions

- Dataset is simulated. Patterns are based on published research
  on student performance but numbers are not from a real institution
- "Fail" = average below 40 OR any single subject below 35
- All 5 subjects are weighted equally in the average
- Marks are out of 100

---

## Requirements

Python 3.8+, see requirements.txt

---

## Author

**Bhavesh Raut**
B.E. (AI & Data Science) | MBA — Business Analytics (SPPU)

[LinkedIn] | [GitHub]
