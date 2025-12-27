# Data Model Documentation for SAP30 CMRL Project

## Overview
This document outlines the data model for the SAP30 CMRL project, which is designed to manage users, projects, and tasks using a graph database (Neo4j). The data model captures the relationships and attributes of the key entities involved in the project management system.

## Entities

### User
- **Attributes**:
  - `id`: Unique identifier for the user (Primary Key).
  - `username`: Unique username for the user.
  - `email`: Email address of the user.
  - `full_name`: Full name of the user.
  - `created_at`: Timestamp of when the user was created.
  
- **Relationships**:
  - `APPARTIENT_A`: Connects the user to projects they are part of.
  - `AFFECTE_A`: Connects the user to tasks they are assigned to.

### Project
- **Attributes**:
  - `id`: Unique identifier for the project (Primary Key).
  - `name`: Name of the project.
  - `description`: Brief description of the project.
  - `start_date`: Start date of the project.
  - `end_date`: End date of the project.
  - `created_at`: Timestamp of when the project was created.
  
- **Relationships**:
  - `APPARTIENT_A`: Connects projects to users who are part of them.
  - `CONTAINS`: Connects projects to tasks associated with them.

### Task
- **Attributes**:
  - `id`: Unique identifier for the task (Primary Key).
  - `title`: Title of the task.
  - `description`: Detailed description of the task.
  - `status`: Current status of the task (e.g., Pending, In Progress, Completed).
  - `due_date`: Due date for the task.
  - `created_at`: Timestamp of when the task was created.
  
- **Relationships**:
  - `AFFECTE_A`: Connects tasks to users who are assigned to them.
  - `PART_OF`: Connects tasks to the projects they belong to.

## Data Model Diagram
*Insert a diagram here that visually represents the entities and their relationships.*

## Conclusion
This data model serves as the foundation for the SAP30 CMRL project, enabling efficient management of users, projects, and tasks through a graph-based approach. The relationships defined will facilitate complex queries and enhance the overall functionality of the project management system.