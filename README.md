# Candidate-to-Vacancy Matching Framework

A data-informed matching model that aligns client profiles with live job vacancies across London, built to support workforce analytics and reduce time-to-placement.

## Background

With over 100 clients on caseload and dozens of live vacancies coming in weekly from employer partners, manually matching people to roles doesn't scale. Advisers were relying on memory and gut feel about who might suit what. This framework scores candidates against vacancies on the criteria that actually predict a successful placement, so advisers get a shortlist instead of a blank page.

## What it does

- Scores each client against each open vacancy based on skills match, sector experience, location proximity, and availability
- Ranks vacancies for a given client (or candidates for a given vacancy)
- Surfaces near-misses — clients who are close to qualifying but missing one or two criteria — so advisers know where light-touch training could unlock a placement
- Outputs a shortlist advisers can review and act on, not a black-box decision

## Tools used

- Python
- Pandas
- Basic weighted scoring (not machine learning — deliberately kept transparent so advisers can see and challenge how a score was reached)

## Approach

I kept the matching logic rule-based and interpretable rather than reaching for anything more complex. Advisers need to be able to explain to a client why a vacancy was or wasn't suggested, and a transparent weighted score does that better than a model that can't show its working. This approach contributed to a measurable year-on-year improvement in successful job placements when it was rolled out.

## Files in this repo

- `matching_framework.py` — scoring and ranking logic
- `sample_clients.csv` / `sample_vacancies.csv` — synthetic input data

## How to run

```
pip install pandas
python matching_framework.py
```

## Note on data

All client and vacancy data in this repository is synthetic and generated for demonstration purposes only.
