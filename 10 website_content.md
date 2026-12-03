# Optimizing Digital Advertising Budget Allocation Using Mathematical Modelling

## Introduction
Digital advertising requires businesses to allocate limited resources across campaigns with different acquisition costs. This project investigates whether mathematical optimization can improve the allocation of a fixed budget without increasing total expenditure.

## Research question
How can mathematical optimization be used to allocate a fixed advertising budget across digital campaigns to maximize conversions?

## Dataset and preparation
The Sales Conversion Optimization dataset is publicly available on Kaggle (https://www.kaggle.com/datasets/loveall/clicks-conversion-tracking). It is described as anonymized Facebook advertising data containing 1,143 ad records and 11 variables across three company campaigns. Approved conversions represent reported purchases. The preliminary analysis uses campaign totals published by Deji Akeredolu (2025): https://rstudio-pubs-static.s3.amazonaws.com/1365158_ecbfe1aa3d254a32880bdb6b97eb751e.html. The reported results are based on published campaign totals and have not been independently verified against the original observations. Zero-spend records are retained because they may contain attributed conversions. Monetary amounts are reported in dataset spending units.

## Analysis 1: Campaign performance
Campaign-level CPA is calculated as total expenditure divided by total approved conversions, rather than averaging individual ad CPAs. Campaigns 916, 936 and 1178 have historical CPAs of 6.24, 15.81 and 63.83 respectively. Campaign 1178 generated 872 purchases but accounted for approximately 95% of expenditure. Campaign 916 generated only 24 purchases, despite its much lower CPA. Figure 1 compares historical acquisition costs.

## Mathematical framework and Analysis 2
Let x_i denote allocated expenditure and r_i denote historical approved conversions divided by historical expenditure for campaign i. The objective is to maximize sum(r_i*x_i), subject to sum(x_i)=58,705.23 and 0.75*s_i <= x_i <= 1.25*s_i, where s_i is historical campaign expenditure. The 25% bounds are illustrative operational constraints chosen to limit extrapolation. The linear program is solved using scipy.optimize.linprog with the HiGHS solver.

## Results and discussion
The historical allocation of 149.71, 2,893.37 and 55,662.15 spending units changes to approximately 187.14, 3,616.71 and 54,901.38. The model projects 1,118.83 approved conversions compared with 1,079 historical conversions, a 3.69% improvement at unchanged total expenditure. Figure 2 compares budget allocations using a logarithmic scale to make small campaigns visible. The improvement is a mathematical scenario, not an observed or validated causal effect.

## Limitations and conclusion
Historical average efficiency is assumed to remain constant when budgets change. The data do not establish marginal returns, campaign capacity, causal effects or revenue. Zero-spend attributed purchases can also inflate historical efficiency. Campaign 916 has a small historical budget and its performance may not scale. The findings support controlled budget reallocation experiments rather than immediate large-scale changes. Mathematical optimization provides a transparent framework for comparing alternative budget allocations under explicit assumptions.

## Source code
https://github.com/abouchama-mohamed/advanced-ma-project
