# AuthKit
A reusable authentication and identity management solution built with FastAPI, Dart, and Flutter.

## Architecture

AuthKit is organized as a Three-Tier Architecture:

| Layer | Project location | Responsibility |
|---|---|---|
| Presentation Layer | `demo_app/` and `authentication_sdk/` | Flutter demo UI and Dart SDK used to communicate with the Backend API. |
| Business Logic Layer | `backend/app/` | FastAPI endpoints, request/response schemas, and authentication and session services. |
| Data Access Layer | `backend/database/`, `backend/models/`, and `backend/repositories/` | SQLite connection setup, User and Session models, and data repositories. |

Requests flow from the Flutter app through the Authentication SDK to the FastAPI Backend, then through the data repositories to SQLite. Responses return along the same path in reverse. The current Python and Dart files are scaffolding with explanatory comments; application logic and API endpoints have not yet been implemented.

See the [Three-Tier Architecture](docs/architecture/three-tier-architecture.md) document for the detailed structure, component responsibilities, and SOLID guidance.

## Documentation

The project documentation is organized into the following sections:

| Document | Description |
|---|---|
| [Project Analysis](docs/analysis/project-analysis.md) | Project overview, problem, goals, and scope. |
| [Requirements](docs/analysis/requirements.md) | Functional and non-functional requirements and use cases. |
| [Technical Overview](docs/analysis/technical-overview.md) | System components, technologies, and technical overview. |
| [Three-Tier Architecture](docs/architecture/three-tier-architecture.md) | Layer responsibilities, project structure, and component communication. |
| [System Design Overview](docs/design/design_overview.md) | Overview of the system design documents and design artifacts. |
| [Data Flow Diagrams](docs/design/dfd/data_flow_diagrams.md) | Data flows, processes, external entities, and data stores. |
| [Entity Relationship Diagram](docs/design/erd/entity_relationship_diagram.md) | Database entities, keys, constraints, and relationships. |
| [Database Data Dictionary](docs/design/data_dictionary/database_data_dictionary.md) | Database tables, fields, data types, keys, and constraints. |
| [Authentication Algorithms](docs/design/algorithms/authentication_algorithms.md) | Pseudocode for account, login, permission, and admin operations. |
| [Authentication Flow Charts](docs/design/flow_charts/authentication_flow_charts.md) | Visual execution paths and decision points for authentication operations. |
| [Design Tools](docs/design/tools_used/design_tools.md) | Tools used to create diagrams, documentation, and design assets. |

 
# Developers:
- Mohammed Alshabibi - @m-devboss
- Yahya Alalie
- Farooq
- Mazen
- Ali
- azz
