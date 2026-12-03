# Optimizing Digital Advertising Budget Allocation Using Mathematical Modelling

Research question: How can mathematical optimization be used to allocate a fixed advertising budget across digital campaigns to maximize conversions?

## Data and provenance
Original dataset: https://www.kaggle.com/datasets/loveall/clicks-conversion-tracking
CSV mirror: https://raw.githubusercontent.com/SusanCloy/KAG_ConversionAnalysis/main/KAG_conversion_data.csv
Published campaign totals used in the preliminary run: Deji Akeredolu (2025), https://rstudio-pubs-static.s3.amazonaws.com/1365158_ecbfe1aa3d254a32880bdb6b97eb751e.html
The results and figures are based on published campaign-level totals. Independent verification against the original observations was not performed.

## Reproduction
Python dependencies are specified in `requirements.txt`. The script supports raw-data processing (`python analysis.py`) and reproduction of the reported aggregate-based results (`python analysis.py --published-summary`).

## Methods and findings
CPA is total spend divided by approved purchases. The linear program maximizes the sum of campaign budget times historical purchases per spending unit, keeping total spend fixed and each campaign within 75–125% of its historical spend. The bounds are scenario assumptions, not estimated capacity limits.
Historical spending: 58,705.23 units; historical purchases: 1,079. Projected purchases: 1,118.83 (+3.69%). Campaign 916 has the lowest historical CPA (6.24); campaign 1178 has the highest (63.83). These are conditional projections, not causal estimates or observed improvements. Constant returns, attribution, audience differences and unknown currency limit interpretation.

## Repository structure
- analysis.py: cleaning, aggregation, linear programming and plotting
- published_summary.csv: published campaign aggregates
- results.csv: preliminary computed results
- figures/: two PDF figures and PNG website versions
- requirements.txt: Python dependencies
- website_content.md: website content

Website URL: https://iwya.be
