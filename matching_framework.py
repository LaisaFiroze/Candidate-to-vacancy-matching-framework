"""
Candidate-to-vacancy matching framework

Scores clients against open vacancies on skills overlap, sector
experience, location, and availability. Deliberately rule-based
rather than ML - advisers need to be able to explain a match to a
client, not just trust a score.

Run: python matching_framework.py
"""

import pandas as pd

# scoring weights - tuned by trial and error against which matches
# actually converted to placements
WEIGHTS = {
    "skills_overlap": 50,
    "sector_match": 20,
    "location_match": 15,
    "availability_match": 15,
}

NEAR_MISS_THRESHOLD = 60  # score below full match but worth a second look


def parse_skills(skill_string):
    return set(s.strip().lower() for s in skill_string.split(","))


def score_match(client, vacancy):
    client_skills = parse_skills(client["skills"])
    vacancy_skills = parse_skills(vacancy["required_skills"])

    overlap = client_skills & vacancy_skills
    skills_score = (len(overlap) / len(vacancy_skills)) * WEIGHTS["skills_overlap"]

    sector_score = WEIGHTS["sector_match"] if client["sector_experience"] == vacancy["sector"] else 0
    location_score = WEIGHTS["location_match"] if client["borough"] == vacancy["borough"] else 0

    availability_ok = client["available_from_days"] <= vacancy["start_by_days"]
    availability_score = WEIGHTS["availability_match"] if availability_ok else 0

    # transport is a hard filter, not a partial score - if a vacancy needs
    # a car and the client doesn't have one, it's not a realistic match
    if vacancy["transport_required"] == 1 and client["has_own_transport"] == 0:
        return 0, overlap

    total = skills_score + sector_score + location_score + availability_score
    return round(total, 1), overlap


def build_shortlist(clients_df, vacancies_df):
    results = []
    for _, vacancy in vacancies_df.iterrows():
        for _, client in clients_df.iterrows():
            score, overlap = score_match(client, vacancy)
            if score == 0:
                continue
            results.append({
                "vacancy_id": vacancy["vacancy_id"],
                "client_id": client["client_id"],
                "score": score,
                "matched_skills": ", ".join(overlap) if overlap else "-",
                "is_near_miss": score < NEAR_MISS_THRESHOLD,
            })
    return pd.DataFrame(results).sort_values(["vacancy_id", "score"], ascending=[True, False])


def main():
    clients = pd.read_csv("sample_clients.csv")
    vacancies = pd.read_csv("sample_vacancies.csv")

    shortlist = build_shortlist(clients, vacancies)

    print("Top match per vacancy:\n")
    top_matches = shortlist.loc[shortlist.groupby("vacancy_id")["score"].idxmax()]
    print(top_matches.to_string(index=False))

    near_misses = shortlist[shortlist["is_near_miss"] & (shortlist["score"] > 0)]
    print(f"\n{len(near_misses)} near-miss matches worth a second look "
          f"(good skills fit, missing one or two criteria).")

    shortlist.to_csv("shortlist_output.csv", index=False)
    print("\nFull shortlist saved to shortlist_output.csv")


if __name__ == "__main__":
    main()
