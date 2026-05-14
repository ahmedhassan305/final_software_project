# Kitchen Catalogue Management System

Flask web application for managing a kitchen product catalogue, built as a complete software engineering course project with working CRUD flows, customer/admin screens, SQLite persistence, automated tests, UML diagrams, and a written SDLC report.

The GitHub repository name is still `final_software_project`, but the real project is the **Kitchen Catalogue Management System**. The README intentionally leads with the product name so hiring reviewers understand the work before seeing the coursework-style repo name.

## Hiring Signal

- Implements a complete catalogue workflow instead of isolated pages.
- Includes admin product management, customer registration/login screens, search, category filtering, and product details.
- Ships with test cases, UML diagrams, and a formal report, which makes it easy to evaluate the design process.
- Keeps runtime data (`database.db`) out of Git while auto-creating sample data on first run.

## Main Features

- Home page with project overview and featured products
- Product catalogue with search and category filter
- Product details page
- Customer registration and login pages
- Admin login page
- Admin dashboard
- Add, edit, and delete product operations
- SQLite database with sample seed data

## Technologies Used

- Python
- Flask
- SQLite
- HTML, CSS, JavaScript
- Bootstrap 5

## Project Structure

```text
final_software_project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
├── static/
├── docs/
├── diagrams/
└── tests/
```

## Setup and Run

1. Open a terminal in the project folder:

```bash
cd final_software_project
```

2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Run the Flask application:

```bash
python app.py
```

4. Open the browser and visit:

```text
http://127.0.0.1:5000/
```

## Admin Login

- Username: `admin`
- Password: `admin123`

## Customer Account

- Register a new customer from `/register`
- Log in from `/login`
- Customer login is included only as a basic feature for testing and demonstration

## Testing

Run the automated tests with:

```bash
pytest
```

## Documentation

- SDLC report: `docs/REPORT.md` and `docs/REPORT.pdf`
- UML source collection: `docs/UML_PLANTUML.md`
- Test cases: `docs/TEST_CASES.md`
- PlantUML files: `diagrams/*.puml`

## Notes

- The application automatically creates the SQLite database and inserts sample data on the first run.
- `database.db` is local runtime data and is not included in the repository.
- The UI is intentionally simple and easy to explain in a final project discussion.
