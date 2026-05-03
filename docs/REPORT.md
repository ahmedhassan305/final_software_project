# Cover Page Placeholder

**Project Title:** Kitchen Catalogue Management System  
**Course:** Software Engineering  
**Student Name(s):** ____________________  
**Student ID(s):** ____________________  
**Instructor:** ____________________  
**Submission Date:** May 3, 2026  

---

# Abstract

This project presents the design and implementation of a simple web-based Kitchen Catalogue Management System. We built the system to solve a small but realistic problem: storing and presenting product information in a structured way while also giving an administrator the ability to maintain the catalogue easily. The final system allows visitors to browse the home page, open the catalogue, search products, filter by category, and view detailed product information. In addition, the administrator can log in and manage products by adding, editing, and deleting records. We also included a simple customer registration and login feature because it was easy to implement and useful for testing.

We developed the system using Python Flask for the application logic, SQLite for the database, and HTML, CSS, JavaScript, and Bootstrap for the user interface. We documented the work using the Software Development Life Cycle (SDLC) structure required in the assignment. The report explains the requirements, design decisions, implementation approach, testing activities, and maintenance considerations. UML diagrams were prepared to model the system from behavioral and structural views. The final result is a complete and understandable student-level software project with working software, written documentation, and UML models.

\pagebreak

# Introduction

In this project, we developed a small software application called the Kitchen Catalogue Management System. The system was designed as a web-based catalogue where users can browse kitchen products and the administrator can manage the catalogue through a dashboard. We selected this project idea because it fits the assignment requirements, solves a real and familiar problem, and can be implemented clearly within a short time.

In daily life, many small shops, home businesses, and social media stores display products in a basic way. They may post items manually, keep product details in notebooks or spreadsheets, and update stock information without a centralized system. This makes product browsing less organized and management more difficult. For a software engineering project, a catalogue system is a good example because it contains real software behavior, user interaction, data storage, and clear system outputs, while still remaining simple enough to explain during discussion.

We wanted the project to be practical, not only theoretical. For this reason, we focused on producing a working Flask application with database support, multiple pages, simple forms, and proper route handling. At the same time, we wanted the software engineering side to be visible. Therefore, we documented the project according to SDLC phases and used UML diagrams to show how the system works from different perspectives.

This report uses simple and student-level language. We intentionally avoided making the system too large or too complex. Our goal was to produce a clean final submission that demonstrates software process activities such as specification, development, validation, and evolution in a balanced way.

# Problem Statement

The main problem addressed in this project is that product information is often not managed in an organized software system, especially in small catalogue-based businesses. When products are stored informally, several difficulties appear:

- product details may be inconsistent,
- searching products becomes slow,
- stock information may be forgotten or outdated,
- updates require manual editing in many places,
- and customers do not get a clear browsing experience.

We wanted to create a lightweight system that stores all product data in one place and shows it to users through a clear interface. The administrator also needs a simple way to update the catalogue without editing code directly. The software therefore had to support two main sides of the problem:

- a user side for viewing catalogue information,
- and an admin side for maintaining catalogue data.

The challenge was not to build a full e-commerce website with payment, orders, and shipping. Instead, the challenge was to build a focused catalogue management system that is realistic, useful, and complete within the scope of a student software engineering course.

# Project Objectives

The main objective of this project was to build a working software application that meets the assignment requirements and demonstrates SDLC understanding. From that main objective, we defined the following smaller objectives:

- to create a web-based system that displays kitchen products clearly,
- to allow users to search and filter products,
- to provide a product details page for each item,
- to allow the administrator to add, edit, and delete products,
- to store product data permanently using SQLite,
- to design the project using a simple layered or MVC-style structure,
- to test the software using unit, integration, and system testing ideas,
- and to document the project with UML diagrams and an SDLC report.

Another important objective was to keep the solution simple enough for presentation and explanation. We did not want to submit a very large application that contains many unfinished features. Instead, we aimed for a smaller but complete system that works correctly and matches the documentation.

# System Scope

The scope of this project is limited to a kitchen product catalogue. The system is not a full online store. It focuses on product presentation and product management only. The final system includes the following implemented pages and functions:

- home page,
- public catalogue page,
- search by keyword,
- filter by category,
- product details page,
- customer registration,
- customer login and logout,
- admin login and logout,
- admin dashboard,
- add product,
- edit product,
- delete product,
- SQLite database creation and sample data seeding.

The system does not include the following features in the current version:

- shopping cart,
- online payment,
- order history,
- shipping and delivery,
- email notifications,
- image upload from local device,
- advanced admin roles,
- analytics dashboard,
- deployment to a public server.

We set these limits on purpose. By controlling the scope, we reduced development risk and made sure the final project remained understandable and testable. This also helped us align the implementation with the actual time available.

# Functional Requirements

The functional requirements define what the system must do.

- FR-1: The system shall display a home page that introduces the project.
- FR-2: The system shall display a catalogue of kitchen products stored in the database.
- FR-3: The system shall allow users to search for products by product name.
- FR-4: The system shall allow users to search for products by category text.
- FR-5: The system shall allow users to filter products using a category dropdown.
- FR-6: The system shall display a product details page for a selected product.
- FR-7: The system shall allow a customer to register a simple account.
- FR-8: The system shall allow a customer to log in and log out.
- FR-9: The system shall allow an administrator to log in.
- FR-10: The system shall restrict the dashboard to logged-in administrators.
- FR-11: The system shall allow the administrator to view all products in a dashboard table.
- FR-12: The system shall allow the administrator to add a new product.
- FR-13: The system shall allow the administrator to edit an existing product.
- FR-14: The system shall allow the administrator to delete a product.
- FR-15: The system shall validate required product form fields before saving.
- FR-16: The system shall store product, admin, and user data in SQLite.
- FR-17: The system shall automatically create the database tables if they do not exist.
- FR-18: The system shall insert sample product data on the first run.

# Non-Functional Requirements

The non-functional requirements define the quality expectations of the system.

- NFR-1: Usability. The interface should be simple and easy to understand for normal users and the administrator.
- NFR-2: Performance. Catalogue pages should load quickly because the application uses a lightweight local database.
- NFR-3: Reliability. Invalid inputs should be handled with messages instead of causing application crashes.
- NFR-4: Maintainability. The code should be readable and organized so future students can modify it.
- NFR-5: Portability. The application should run locally with simple setup commands.
- NFR-6: Security. Passwords should be stored as hashed values, not plain text.
- NFR-7: Availability. The system should initialize its database automatically during first use.
- NFR-8: Scalability. The design should allow a move to a larger database later if the project grows.
- NFR-9: Documentation. The system should be supported by diagrams, test cases, and an SDLC report.

\pagebreak

# SDLC Model Used

We used a simple iterative development style influenced by Agile ideas, but we documented the project using the traditional SDLC phases required by the assignment. This was a practical choice for a small project. We did not follow a strict large-company process, but we still moved through the important software process activities in a clear way.

The project reflects the four core activities commonly discussed in software engineering:

- **Specification:** we identified the system problem, project scope, stakeholders, and requirements.
- **Development:** we designed the pages, routes, database tables, and then implemented the system in Flask.
- **Validation:** we tested the software using automated and manual methods to check correctness.
- **Evolution:** we recorded future maintenance and possible improvements after the first version.

We preferred this simple approach because it allows steady progress. When we discovered a small issue during implementation, we could adjust the design without losing the SDLC structure. This is similar to how small Agile-style projects often work in practice. Even though the implementation moved iteratively, the final report still separates the work into requirements, design, implementation, testing, and maintenance for clarity.

# Requirements Phase

The requirements phase was important because it defined what the final system should and should not include. A common problem in student projects is adding too many ideas at once. We wanted to avoid this. Therefore, we focused on a core catalogue management problem and selected only the features needed to solve it.

## Stakeholders

The main stakeholders identified in this project were:

- visitor or public user who wants to view products,
- registered customer who may log in,
- administrator who maintains the product data,
- and the course instructor who evaluates software behavior and documentation quality.

Each stakeholder has different expectations. Visitors mainly need quick browsing and clear product information. Customers need a simple account experience. The administrator needs full control over product records. The instructor needs to see that the software is working and properly documented.

## Requirement Elicitation

We derived the project requirements from two main sources:

1. the assignment instructions,
2. the selected project idea and expected system behavior.

From the assignment, we knew the project had to include working software, UML diagrams, and a report that follows SDLC phases. From the project idea, we knew the software had to support browsing and product management. We also used course concepts such as functional and non-functional requirements to organize the analysis clearly.

## Requirement Analysis

After gathering the initial requirements, we analyzed them to decide what to implement immediately and what to leave for future work. We decided that browsing the catalogue and admin CRUD operations were the most essential functions. These directly solve the project problem and create a useful software demonstration.

Some possible features were rejected from the first version because they would increase complexity without improving the core objective. For example, adding online payment would require orders, checkout logic, and larger security concerns. This would shift the project from a simple catalogue system to a full e-commerce system, which was not necessary for the assignment.

## User Stories

To make the requirements easier to understand, we summarized several user stories:

- As a visitor, we want to open the home page and understand what the system does.
- As a visitor, we want to browse all available products.
- As a visitor, we want to search by product name or category.
- As a visitor, we want to open a product details page to read more information.
- As a customer, we want to register and log in with a simple account.
- As an administrator, we want to log in and manage the catalogue from one dashboard.
- As an administrator, we want to add new products so the catalogue can grow.
- As an administrator, we want to edit products so outdated information can be corrected.
- As an administrator, we want to delete products that are no longer available.

## Constraints and Assumptions

During the requirements phase, we also identified several project constraints:

- the system should be simple and quick to finish,
- the technology stack should remain Flask and SQLite,
- the implementation should stay student-level and readable,
- the application should run locally without complex deployment steps,
- and the report should match the actual system behavior.

We assumed that the application would be demonstrated locally on one computer, that the number of products would remain small, and that the admin login would be simple rather than enterprise-level.

## Why These Requirements Were Suitable

These requirements were suitable because they are realistic, testable, and achievable. They also give enough material for UML modeling and SDLC documentation. Most importantly, they are directly connected to the implemented software instead of being theoretical features that do not exist in the final application.

\pagebreak

# Design Phase

In the design phase, we converted the requirements into a clear technical structure. The aim was to decide how the system should be organized before and during implementation. Since the project is small, the design is intentionally simple, but it still follows common software engineering ideas.

## Architectural Design

We used a layered architecture with an MVC-style separation.

- **Presentation Layer:** this includes the HTML templates, Bootstrap-based layout, custom CSS, and small JavaScript behavior.
- **Application Logic Layer:** this includes Flask routes and helper functions that process requests, validate inputs, and decide which template to return.
- **Data Layer:** this includes the SQLite database, database initialization, and SQL queries for products, admins, and users.

This architecture fits the project because it separates interface concerns from business logic and data storage. Although the logic is mostly implemented in one file, the responsibilities are still conceptually separated. This is enough for a student project and easy to explain during discussion.

## Database Design

The system uses three database tables:

### Product Table

- `id`
- `name`
- `category`
- `description`
- `price`
- `image_url`
- `stock_quantity`

The product table is the main table in the application. It stores all catalogue data shown on the public pages and the admin dashboard.

### Admin Table

- `id`
- `username`
- `password_hash`

The admin table stores the administrator login data. The password is stored in hashed form for better security than plain text.

### User Table

- `id`
- `username`
- `password_hash`

The user table stores simple customer accounts used for registration and login testing.

## Interface Design

We designed the user interface to be clear, clean, and easy to navigate. The application includes the following pages:

- home page,
- catalogue page,
- product details page,
- customer registration page,
- customer login page,
- admin login page,
- admin dashboard,
- add product page,
- edit product page.

The design uses Bootstrap for responsiveness and a custom stylesheet for colors, typography, cards, and layout details. We selected a simple visual style so the project looks presentable without becoming too complex. The interface is meant to support the software functionality rather than distract from it.

## Input, Process, and Output Design

From a design point of view, the system follows a simple input-process-output flow.

- **Input:** users enter search terms, choose categories, or submit forms such as login and product forms.
- **Process:** Flask routes receive the request, validate input, query or update the SQLite database, and choose the response.
- **Output:** the system returns HTML pages, flash messages, updated product lists, or product details.

This simple design helps explain the application clearly. It also connects well to the sequence and activity diagrams.

## UML Modeling

We used UML diagrams to show the system from several viewpoints. These diagrams are based on the implemented application and the actual routes and data in the project.

### Use Case Diagram

The use case diagram shows the main actors and how they interact with the system. We separated the use cases into public access, customer actions, and admin actions so the layout is easier to read. This diagram is useful because it gives a high-level view of system functionality before reading the code.

![Use Case Diagram](../diagrams/use_case.png)

### Sequence Diagram

The sequence diagram focuses on one important interaction: the administrator adding a product. It shows the order of communication between the browser, Flask application, and SQLite database. This helps explain how the request flows through the system and how validation happens before database insertion.

![Sequence Diagram](../diagrams/sequence.png)

### Activity Diagram

The activity diagram models the catalogue browsing process. It begins when the catalogue page is opened, then shows optional search and category filtering, and finally shows the transition to the product details page if a product is selected. This diagram is useful because it represents user flow and decision points clearly.

![Activity Diagram](../diagrams/activity.png)

### Conceptual Class Diagram

The class diagram in this project is best described as a **conceptual class diagram**. The reason is that the final Flask application is implemented mostly in `app.py`, not as a large object-oriented system with many separate classes. Even so, the conceptual class diagram is still useful because it models the main entities and responsibilities in the system: `Product`, `Admin`, `User`, the controller behavior, and database management responsibilities.

![Conceptual Class Diagram](../diagrams/class_diagram.png)

### Product Lifecycle State Machine Diagram

The state machine diagram represents the lifecycle of a product record rather than a user session. A product is created, becomes available when a valid record is added, may be updated, may become out of stock if quantity reaches zero, and may finally be deleted. This matches the product management behavior of the implemented system, even though the states are conceptual and not stored as a separate field in the database.

![Product Lifecycle State Machine](../diagrams/state_machine.png)

## Why the Design Was Suitable

The chosen design was suitable because it balances simplicity and correctness. It uses a technology stack that is easy to set up, a database that works well for small projects, and an interface structure that matches the software features directly. The design also creates a strong connection between the report, the diagrams, and the final implementation.

\pagebreak

# Implementation Phase

In the implementation phase, we transformed the design into a working software product. The implementation was done using tools that are common, lightweight, and suitable for academic work.

## Development Environment

The project was developed using:

- Python 3,
- Flask,
- SQLite,
- HTML,
- CSS,
- JavaScript,
- Bootstrap 5,
- Pytest,
- ReportLab,
- PlantUML.

This environment was chosen because it supports fast development and does not require complicated server setup. Flask is especially useful for small projects because it is easy to understand and flexible enough for form handling, templating, and database interaction.

## Project Structure

The implemented project structure is organized as follows:

- `app.py` contains the core Flask application.
- `templates/` contains HTML pages for the interface.
- `static/css/style.css` contains custom styling.
- `static/js/script.js` contains client-side behavior such as delete confirmation.
- `database.db` stores the SQLite data.
- `docs/` stores the report, UML collection, test cases, and helper scripts.
- `diagrams/` stores PlantUML source files and exported PNG images.
- `tests/` stores automated tests.

This structure is simple, but it gives clear separation between application logic, interface files, tests, and documentation.

## Main Route Design

The application logic is centered around Flask routes. Each route handles one part of the user or admin workflow.

- `/` displays the home page with featured products.
- `/catalogue` displays all products and supports search and filtering.
- `/product/<id>` displays detailed information about one product.
- `/register` allows a customer to create an account.
- `/login` allows a customer to log in.
- `/logout` logs out the customer.
- `/admin/login` allows the administrator to log in.
- `/admin/logout` logs out the administrator.
- `/admin/dashboard` shows the admin table of products.
- `/admin/products/add` adds a new product.
- `/admin/products/<id>/edit` edits a product.
- `/admin/products/<id>/delete` deletes a product.

These routes reflect the main use cases identified earlier in the report.

## Database Initialization and Seeding

One useful implementation decision was to initialize the database automatically. When the application starts, it creates the required tables if they do not already exist. It also checks whether the database contains products and admin data. If the database is empty, it inserts:

- a default admin account,
- and several sample kitchen products.

This makes the project easier to run and demonstrate. The interface looks complete immediately after launching the application, which is helpful for a final project submission.

## Input Validation

We implemented simple validation logic for product forms. The validation checks:

- whether the product name is provided,
- whether the category is provided,
- whether the description is provided,
- whether the price is a valid non-negative number,
- and whether the stock quantity is a valid non-negative integer.

If invalid data is submitted, the form is not saved and the user sees error messages. This is important for reliability because it prevents bad data from being inserted into the database accidentally.

## Authentication Logic

The system uses basic session-based authentication. The administrator logs in using a username and password stored in the database as a hash. Customers can also register and log in using a simple account flow. We intentionally kept authentication simple because the assignment focuses on a complete catalogue system, not advanced security engineering.

Even with this simple design, passwords are not stored as plain text. Instead, password hashing is used through Werkzeug helpers. This is a better practice and supports the non-functional security requirement.

## Reusable Components

Although the application is small, we reused several components to make the code cleaner:

- a shared base template for navigation and footer,
- a common database access helper,
- a common product validation function,
- flash messages for user feedback,
- and a shared table structure for product listing.

This reuse improves maintainability and reduces repeated code. It also supports the maintenance phase later because future changes can be applied more easily.

## User Interface Implementation

The front end was implemented using server-rendered HTML templates. Each template has a specific responsibility. For example:

- `home.html` presents the system overview,
- `catalogue.html` displays products and filters,
- `product_details.html` shows one product in detail,
- `admin_dashboard.html` shows a table of products,
- `add_product.html` and `edit_product.html` provide forms for CRUD operations.

The styling uses Bootstrap for layout and responsiveness, while the custom stylesheet adds a more polished visual style. We kept the interface student-level, but still made it presentable enough for submission and demonstration.

## Limitations of the Current Implementation

The implementation works correctly for the selected scope, but it has some limitations:

- it is designed for local use,
- the admin system is simple,
- the state machine lifecycle is conceptual and not stored as a database field,
- product images are referenced by URL instead of uploaded to the server,
- and SQLite is suitable mainly for small-scale use.

These limitations are acceptable for this version because they do not prevent the system from meeting the assignment requirements.

\pagebreak

# Testing Phase

The testing phase was used to check whether the system works correctly and whether it satisfies the defined requirements. Testing is part of the validation activity in the software process. Even though the project is small, testing is still necessary because it increases confidence in the final product.

## Testing Objectives

The main testing objectives were:

- to confirm that the application starts correctly,
- to verify that the main pages load,
- to confirm that admin operations work as expected,
- to verify that customer registration and login behave correctly,
- to check that search and filtering behave correctly,
- and to make sure invalid input does not break the system.

## Test Environment

The system was tested locally on the development machine using Python, Flask, and SQLite. Automated tests were written using Pytest. We also used the Flask test client to simulate requests without needing a browser for every step.

This testing setup is appropriate for a small Flask application because it allows both quick automated checking and manual confirmation of page behavior.

## Testing Levels

### Unit Testing

Unit testing was used for smaller pieces of logic, especially the product form validation function. We checked whether invalid product values produced the correct errors. This helps make sure that the validation logic is correct independently from the user interface.

### Integration Testing

Integration testing was used to verify interaction between the Flask routes and the SQLite database. For example, when we tested product creation, we did not only check the route response. We also checked whether the new record actually existed in the database afterward. This confirms that multiple parts of the system work together.

### System Testing

System testing treated the full application as one complete product. We verified full flows such as:

- opening the home page,
- browsing the catalogue,
- viewing product details,
- registering a user,
- logging in as a user,
- logging in as admin,
- adding a product,
- editing a product,
- deleting a product,
- and searching for a product.

System testing is useful because it reflects how the application will be used during a real demonstration.

### User Testing

We also performed simple user-oriented checking by observing whether the navigation and page structure felt clear. For example, we checked whether a normal user could find the catalogue page easily and whether an admin could locate product management features quickly. This kind of testing is less formal, but still valuable for usability.

## Validation Testing and Defect Testing

The course distinguishes between validation testing and defect testing, and both ideas apply here.

- **Validation testing** asks whether the software does what users need. In our project, this means checking whether the catalogue is browsable, whether product details are shown, and whether the admin can manage products.
- **Defect testing** asks whether the software contains faults or incorrect behavior. In our project, this includes invalid login attempts, invalid form data, and attempts to access admin pages without authorization.

Using both perspectives helped us test not only happy paths but also failure cases.

## Automated Test Cases Implemented

The automated tests in `tests/test_app.py` cover several core behaviors:

- home page loading,
- admin login success,
- customer registration and login,
- add, edit, and delete product flow,
- search and product details,
- and invalid product input validation.

These tests are not very large, but they cover the main system behaviors and give evidence that the software works.

## Manual Test Scenarios

In addition to automated tests, we manually checked the following scenarios in the browser:

- opening the home page and seeing featured products,
- searching products from the catalogue page,
- filtering by category,
- opening a product details page,
- logging in as the admin and accessing the dashboard,
- adding a new product and seeing it appear,
- editing a product and checking that the dashboard updates,
- deleting a product and confirming it disappears,
- logging out and trying to reopen the dashboard.

These manual tests are important because visual and navigation issues are not always visible from automated tests alone.

## Test Results

The test results were successful for the current version of the system. The main routes responded correctly, the admin CRUD functions worked, and the automated tests passed. The application also handled invalid login and invalid form input with feedback messages instead of crashing.

The detailed manual-style test case table is included separately in `docs/TEST_CASES.md`. That file summarizes the test ID, preconditions, steps, expected results, and status for the main scenarios.

## Testing Limitations

There are still some limitations in the testing approach:

- the tests do not cover every possible invalid input,
- performance testing was not done under heavy load,
- browser compatibility testing was limited,
- and the application was not tested in an online deployment environment.

These limitations are acceptable for the current scope, but they point to useful future work.

# Maintenance Phase

The maintenance phase is concerned with what happens after the first version of the software is completed. In software engineering, maintenance is not only bug fixing. It also includes adapting the system, improving it, and preparing it for future growth. This matches the evolution activity discussed in the course.

## Expected Maintenance Types

We expect that the following maintenance types would apply to this project:

- **Corrective maintenance:** fixing bugs discovered after more use or feedback.
- **Adaptive maintenance:** adjusting the system if the environment changes, such as moving from SQLite to another database.
- **Perfective maintenance:** improving the interface, code structure, or user experience.
- **Preventive maintenance:** refactoring repeated code and improving validation before larger issues appear.

## Possible Change Requests

If this project were used for a longer time, some likely change requests would be:

- support for more product categories,
- better product image handling,
- improved dashboard search,
- more than one admin account,
- stronger login restrictions,
- and a more advanced product organization structure.

These requests are realistic because they build on the existing system instead of replacing it completely.

## Future Improvements

The following improvements are suitable for later versions only:

- adding full user account management,
- adding online payment if the system becomes a complete e-commerce application,
- allowing product image uploads instead of external image URLs,
- deploying the application online,
- moving from SQLite to PostgreSQL or MySQL if the system grows,
- adding pagination for large product lists,
- separating categories into their own table,
- improving form validation and error handling,
- refactoring some repeated logic into blueprints or additional modules.

We did not implement these features in the current version because the assignment required a complete but simple project. Mentioning them here is appropriate because the maintenance phase is the correct place to discuss future evolution.

## Long-Term Maintainability

The project is reasonably maintainable for its size because:

- the file structure is simple,
- the database schema is easy to understand,
- the routes are named clearly,
- the templates map directly to system pages,
- and the documentation explains the intended behavior.

At the same time, if the system became much larger, the current single-file Flask structure would need refactoring. For example, routes could be split into blueprints and the database layer could move into separate modules. This is not necessary now, but it is a normal improvement path for a growing Flask project.

# Conclusion

In this project, we built a complete Kitchen Catalogue Management System that satisfies the main requirements of the assignment. The final system includes a working Flask application, SQLite database support, customer registration and login, administrator login, product browsing, search and filtering, product details, and full admin CRUD operations.

We also documented the project using SDLC phases and created UML diagrams that match the system design and behavior. The project demonstrates software process activities such as specification, development, validation, and evolution in a practical and understandable way.

One of the strengths of this project is that it remains realistic without becoming too large. We did not try to include every possible feature. Instead, we focused on building a system that works correctly, looks presentable, and can be explained clearly in a final project discussion. For a student software engineering project, this balance is very important.

Overall, the project achieved its purpose successfully. It provides a useful catalogue management application, clear documentation, and a complete submission package containing software, report content, UML models, and test cases.

# References

1. Course lecture slides:
   - Ch1 Introduction
   - Ch2 Software Processes
   - Ch3 Agile
   - Ch4 Requirements
   - Ch5 Modeling
   - Ch6 Architectural Design
   - Ch7 Design and Implementation
   - Ch8 Testing
   - Ch9 Evolution
2. Ian Sommerville, *Software Engineering*, 10th Edition.
3. Flask Documentation. https://flask.palletsprojects.com/
4. SQLite Documentation. https://www.sqlite.org/docs.html
5. Bootstrap Documentation. https://getbootstrap.com/docs/
