# Project Title: SAP30 - CMRL Module Gestion des Projets & Équipes

## Description
This project is an academic exercise aimed at designing and implementing a project and team management module using a Neo4j graph database. The goal is to master graph modeling, develop a GraphQL API, and manage a project in a small team.

## Features
- **Graph Database**: Utilizes Neo4j for managing relationships between users, projects, and tasks.
- **GraphQL API**: Provides a performant querying service for interacting with the database.
- **User Management**: Allows for the creation, retrieval, updating, and deletion of users.
- **Project Management**: Facilitates the management of projects and associated tasks.
- **Basic Web Interface**: A minimal interface for demonstration purposes.

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd sap30-cmrl-django
   ```
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
4. Set up the environment variables by copying `.env.example` to `.env` and updating the values as needed.

## Running the Project
1. Apply migrations:
   ```
   python manage.py migrate
   ```
2. Run the development server:
   ```
   python manage.py runserver
   ```
3. Access the application at `http://127.0.0.1:8000/`.

## Project Structure
```
sap30-cmrl-django/
├── manage.py
├── sap30_cmr/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── users/
│   ├── projects/
│   └── tasks/
├── graphql_schema/
│   └── schema.py
├── templates/
├── static/
├── requirements.txt
├── .env.example
├── .gitignore
└── docs/
```

## Documentation
- For detailed documentation on the data model, refer to `docs/data-model.md`.
- For architectural details, see `docs/architecture.md`.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for discussion.

## License
This project is for academic purposes only and is not intended for commercial use.