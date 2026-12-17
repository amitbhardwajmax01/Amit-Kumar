def review_projects(projects):
    results = []

    for project in projects:
        if project["score"] >= 50:
            results.append({
                "team": project["team"],
                "idea": project["idea"],
                "score": project["score"],
                "uses_ai": project["uses_ai"]
            })

    return results
