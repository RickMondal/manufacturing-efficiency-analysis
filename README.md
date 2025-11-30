# Manufacturing Performance Analysis

This report examines 2024 quarterly equipment efficiency and contrasts it with the 90% industry benchmark to support predictive maintenance planning.

## Data & Methodology

- **Dataset:** `data/efficiency_2024.csv` (Q1&ndash;Q4 efficiency rates).
- **Script:** `analysis.py` (Python, pandas, seaborn, matplotlib) computes summary metrics and generates the visualization.
- **Visualization:** `figures/efficiency_trend.png` shows the quarterly trajectory with the benchmark overlay.

Run locally:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
```

## Key Findings

- Average efficiency across 2024 is **76.15%**, 13.85 points below the 90% industry target.
- QoQ improvements are inconsistent: Q1 to Q3 climbs 8.68 points, but Q4 slips by 1.80 points, signaling instability.
- Downtime risk is rising in parallel with maintenance spend, matching executive observations.

## Business Implications

- Persistent underperformance threatens production throughput and erodes margin via unplanned maintenance.
- The 13.85-point gap exposes the organization to lost revenue opportunities versus peers already operating at benchmark.
- Variability between quarters complicates capacity planning and inventory alignment for downstream operations.

## Recommendations

1. **Implement predictive maintenance program** leveraging condition-based monitoring to arrest the downward trend.
2. Prioritize assets contributing most to Q4 regression for sensor retrofits and machine learning failure prediction models.
3. Establish cross-functional KPI reviews (Ops, Maintenance, Finance) each quarter to track the efficiency gap and ROI on interventions.

## Contact

- Lead analyst: 23f2000340@ds.study.iitm.ac.in

_Notes: Analysis and documentation drafted with assistance from GPT-5-Codex (Preview)._ 
