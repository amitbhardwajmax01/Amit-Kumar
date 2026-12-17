import json
from processor import review_projects
from mock_api import get_project_data


def main():
    # Read sample input
    with open("sample_input/projects.json", "r") as file:
        projects = json.load(file)

    # Call mock API
    response = get_project_data(projects)

    if response["status"] == "success":
        results = review_projects(response["data"])

        # Save useful output
        with open("results.json", "w") as file:
            json.dump(results, file, indent=4)

        print("Project Review Results")
        print("----------------------")

        for project in results:
            print(f"Team: {project['team']}")
            print(f"Idea: {project['idea']}")
            print(f"Score: {project['score']}")
            print(f"Uses AI: {project['uses_ai']}")
            print()

        print("Results saved in results.json")


if __name__ == "__main__":
    main()
