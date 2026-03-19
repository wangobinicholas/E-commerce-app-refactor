# EcommerceApp Refactoring Design Documentation

## Overview
The `EcommerceApp` has been refactored from a monolithic "God Class" implementation into a modular, 4-tier architecture. This new design emphasizes the **Separation of Concerns**, ensuring that the presentation, business rules, and data access layers are clearly delineated and communicate via well-defined interfaces.

## 4-Tier Architecture

1. **Domain Layer (`models.py`)**
   The core entities of the application (`User`, `Product`, `Order`) implemented as clean data structures or classes devoid of business rules or data access knowledge.

2. **Data Access Layer (`repositories.py`)**
   Abstracts the underlying data store using repository interfaces. The rest of the application interacts with data via methods like `get_by_id`, `save`, and `delete`. This implementation uses an in-memory datastore, which could easily be swapped for a PostgreSQL repository without changing the service layer.

3. **Service Layer (`services.py`)**
   Contains the core business logic. It orchestrates actions between models and repositories. For example, the `OrderService` handles discount calculations, verifies inventory, and coordinates the steps required to finalize an order.

4. **Presentation Layer (`api.py`)**
   Responsible for receiving client requests, doing initial input validation (e.g., schema checking), and returning responses. This layer knows nothing about business rules or data persistence; it merely invokes the Service Layer.

## Architecture Diagram

The following diagram illustrates the unidirectional flow of dependencies inward toward the core models and interfaces:

```mermaid
flowchart TD
    Client((Client App / Browser)) --> API
    
    subgraph Presentation Layer
        API[api.py (Controllers)]
    end
    
    subgraph Business Logic Layer
        Service[services.py (OrderService, etc.)]
    end
    
    subgraph Data Access Layer
        Repository[repositories.py (Interfaces & Impls)]
    end
    
    subgraph Domain Layer
        Model[models.py (Data Entities)]
    end
    
    API -->|Calls| Service
    Service -->|Uses Interfaces| Repository
    Service -->|Uses / Returns| Model
    Repository -->|Instantiates / Hydrates| Model
    
    Database[(Database / Data Store)]
    Repository -.->|Reads/Writes| Database
    
    classDef layerBox fill:#f9f9f9,stroke:#333,stroke-width:2px;
    class API,Service,Repository,Model layerBox;
```
