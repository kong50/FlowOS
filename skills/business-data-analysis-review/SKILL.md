---
name: Business Data Analysis & Review
description: Build a reproducible KPI analysis, funnel and cohort review from supplied structured data.
metadata:
  author: flowos-team

---

# Business Data Analysis & Review

## Inputs
CSV/XLSX or tables, metric definitions, reporting period, segment dimensions, business context and decision to support.

## Workflow
1. Inspect schema, row counts, missingness, duplicates, date coverage and units.
2. Create a metric dictionary with numerator, denominator, grain, filters and owner.
3. Validate totals and reconcile source-to-report differences before analysis.
4. Analyze trend, mix, funnel conversion, cohorts and segment variance where data supports it.
5. Quantify uncertainty and distinguish correlation from causation.
6. Convert findings into prioritized actions with owner, expected signal and follow-up date.

## Deliverables
Data quality note, KPI scorecard, funnel/cohort tables, insight register, caveats and action plan.

## Quality gates
Never fabricate rows or fill unknowns silently. Show sample size and denominator. Flag small samples, seasonality and definition changes. Preserve reproducible calculations.
