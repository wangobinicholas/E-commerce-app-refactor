# 5+ Coupling Issues Identified in the Monolithic EcommerceApp

A monolithic architecture often leads to severe coupling issues that make the codebase difficult to maintain, test, and scale. In analyzing the original `EcommerceApp` implementation, the following major coupling issues were identified:

1. **Database SQL Queries Mixed Directly with UI/API Routing**
   The API controllers or route handlers contained raw SQL strings and executed database queries directly. This perfectly violates the Single Responsibility Principle, making the UI layer entirely dependent on the specific database schema and engine. If the database tables are renamed or the DB technology changes, the API routes must be rewritten.

2. **Business Logic Hardcoded Inside Database Methods**
   Core competitive rules, such as calculating product discounts, applying promotional codes, or verifying inventory limits, were written directly inside the data access code (or even within SQL triggers/stored procedures). This prevents reusing business rules in other contexts (like a batch processing job) without re-running data access operations.

3. **Lack of Dependency Injection (Hardcoded Dependencies)**
   Classes and functions were instantiating their own database connections or service classes internally (e.g., `db = DatabaseConnection()`). This hardcoded instantiation makes unit testing practically impossible because we cannot easily substitute a mock database or a mock service when testing the component in isolation.

4. **Violation of the Single Responsibility Principle (God Class)**
   The `EcommerceApp` class acted as a "God Class" that did everything: handling HTTP requests, opening database connections, executing business logic, sending emails, and dispatching payment gateways. A change to the payment provider requires touching the precise same file as a change to the product UI, drastically increasing the chance of regression bugs and merge conflicts.

5. **Direct Modification of Global State**
   The application relied heavily on global variables for things like the current logged-in user, the shopping cart state, or shared database connections. This approach creates hidden dependencies between completely unrelated parts of the system. For example, if the user authentication function changes the global user state, the checkout function might fail unpredictably, creating fragile code and race conditions in concurrent requests.
