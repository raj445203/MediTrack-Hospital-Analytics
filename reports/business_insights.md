### Analysis 06 – Waiting-Time Analysis by Department

**Objective:** Compare patient waiting times across department referral categories.

**Key Findings:**
- Neurology recorded the highest average waiting time at 36.80 minutes.
- Physiotherapy followed with an average of 36.57 minutes.
- Renal recorded the lowest average waiting time at 34.70 minutes.
- The difference between the highest and lowest averages was 2.10 minutes.
- Neurology had 193 visits, while Renal had 86 visits.

**Business Insight:** Average waiting times were relatively similar across referral categories. Neurology and Physiotherapy had slightly higher averages, suggesting areas that could be investigated further. These results do not establish the reasons for waiting times or identify the actual treatment department responsible.

**SQL Concepts Used:** GROUP BY, COUNT(), AVG(), MIN(), MAX(), ROUND(), ORDER BY.

### Analysis 07 – Monthly Hospital Visit Trends

**Objective:** Analyze monthly hospital visit volumes to identify high- and low-activity periods.

**Key Findings:**
- Total visits analyzed: 9,216.
- Highest monthly visits: August 2024 (530).
- Lowest monthly visits: February 2024 (431).
- May 2024 recorded 519 visits.
- Monthly visit volumes fluctuated throughout the 19-month period.

**Business Insight:** Hospital visit volumes varied across the analysis period, with August 2024 recording the highest number of visits and February 2024 the lowest. These patterns can help management identify periods for further operational investigation.

**SQL Concepts Used:** COUNT(), GROUP BY, ORDER BY.


### Analysis 08 – Month-over-Month Hospital Visit Trends

**Objective:** Evaluate monthly changes in hospital visit volumes compared with the previous month.

**Key Findings:**
- March 2024 recorded the highest monthly increase of 17.40%.
- February 2024 recorded the highest monthly decrease of 15.98%.
- September 2024 recorded another significant decrease of 12.08%.
- May 2024 recorded an increase of 10.66%.
- October 2024 recorded a small increase of 1.07%.

**Business Insight:** Monthly hospital visits fluctuated during the analysis period. The largest increase occurred in March 2024, following a decrease in February. These changes can help management identify periods for further investigation and operational planning. The dataset does not establish the reasons behind these fluctuations.

**SQL Concepts Used:** CTE, WITH, LAG(), OVER(), ORDER BY, NULLIF(), ROUND().