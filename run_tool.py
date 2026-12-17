import json
from processor import review_projects

def main():
    with open("sample_input/projects.json", "r") as file:
        projects = json.load(file)

    results = review_projects(projects)

    print("Project Review Results")
    print("----------------------")

    for project in results:
        print(f"Team: {project['team']}")
        print(f"Idea: {project['idea']}")
        print(f"Score: {project['score']}")
        print(f"Uses AI: {project['uses_ai']}")
        print()

if __name__ == "__main__":
    main()
