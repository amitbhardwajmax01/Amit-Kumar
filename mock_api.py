def get_project_data(projects):
    """Mock API that returns project data."""
    print("Connecting to Mock API...")

    response = {
        "status": "success",
        "data": projects
    }

    return response
