# Test Cases

The following table summarizes the main test cases used for the project.

| Test ID | Test Case | Preconditions | Steps | Expected Result | Status |
|---|---|---|---|---|---|
| TC-01 | Customer registration | Application is running | Open `/register`, enter valid username and password, submit form | New user is stored and redirected to login page with success message | Pass |
| TC-02 | Customer login | Registered customer exists | Open `/login`, enter valid credentials, submit form | Customer is logged in and redirected to catalogue page | Pass |
| TC-03 | Admin login | Default admin account exists | Open `/admin/login`, enter `admin` / `admin123`, submit form | Admin dashboard opens successfully | Pass |
| TC-04 | Add product | Admin is logged in | Open add product page, fill valid product data, submit form | Product is inserted into the database and appears in dashboard | Pass |
| TC-05 | Edit product | Admin is logged in and product exists | Open edit page for a product, modify fields, submit form | Product data is updated in database and dashboard | Pass |
| TC-06 | Delete product | Admin is logged in and product exists | Click delete button and confirm | Product is removed from dashboard and database | Pass |
| TC-07 | Search by keyword | At least one sample product exists | Open catalogue, search for a keyword such as `Knife` | Matching products are displayed | Pass |
| TC-08 | Filter by category | At least one category exists | Open catalogue, choose a category from the filter, submit form | Only products in the selected category are displayed | Pass |
| TC-09 | Product details page | Product exists | Open a product details page from catalogue | Full product information is displayed correctly | Pass |
| TC-10 | Invalid admin login | Application is running | Enter wrong admin username or password | Login fails and error message appears | Pass |
| TC-11 | Invalid product input | Admin is logged in | Submit add/edit form with missing name or invalid numeric values | Form is rejected and validation messages appear | Pass |
| TC-12 | Unauthorized dashboard access | Admin is not logged in | Open `/admin/dashboard` directly | User is redirected to admin login page | Pass |

## Testing Notes

- Automated tests were implemented in `tests/test_app.py`.
- Manual browser checks were also used to verify layout and complete user flows.
- The project uses both validation testing and defect testing concepts from the course.
