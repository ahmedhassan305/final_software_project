# UML Diagrams in PlantUML

This document collects the PlantUML source used for the required diagrams. The same content is also saved in the separate `.puml` files inside the `diagrams` folder.

## 1. Use Case Diagram

```plantuml
@startuml
left to right direction
skinparam actorStyle awesome
skinparam shadowing false
skinparam packageStyle rectangle

actor "Visitor" as Visitor
actor "Customer" as Customer

rectangle "Kitchen Catalogue Management System" {
  package "Public Use Cases" {
    usecase "Browse Home Page" as UC1
    usecase "Browse Catalogue" as UC2
    usecase "Search / Filter Products" as UC3
    usecase "View Product Details" as UC4
  }

  package "Customer Use Cases" {
    usecase "Register Account" as UC5
    usecase "Customer Login" as UC6
  }

  package "Admin Use Cases" {
    usecase "Admin Login" as UC7
    usecase "View Dashboard" as UC8
    usecase "Add Product" as UC9
    usecase "Edit Product" as UC10
    usecase "Delete Product" as UC11
  }
}

actor "Admin" as Admin

Visitor --> UC1
Visitor --> UC2
Visitor --> UC3
Visitor --> UC4
Visitor --> UC5
Customer --> UC6
Customer --> UC2
Customer --> UC3
Customer --> UC4
Admin --> UC7
Admin --> UC8
Admin --> UC9
Admin --> UC10
Admin --> UC11

UC8 .> UC7 : <<include>>
UC9 .> UC7 : <<include>>
UC10 .> UC7 : <<include>>
UC11 .> UC7 : <<include>>

UC1 -[hidden]-> UC2
UC2 -[hidden]-> UC3
UC3 -[hidden]-> UC4
UC5 -[hidden]-> UC6
UC7 -[hidden]-> UC8
UC8 -[hidden]-> UC9
UC9 -[hidden]-> UC10
UC10 -[hidden]-> UC11
@enduml
```

## 2. Sequence Diagram

```plantuml
@startuml
actor Admin
participant "Browser" as Browser
participant "Flask App" as App
database "SQLite Database" as DB

Admin -> Browser : Open add product page
Browser -> App : GET /admin/products/add
App --> Browser : Render add_product.html

Admin -> Browser : Submit product form
Browser -> App : POST /admin/products/add
App -> App : Validate form data

alt Valid input
  App -> DB : INSERT INTO products (...)
  DB --> App : Success
  App --> Browser : Redirect to /admin/dashboard
  Browser -> App : GET /admin/dashboard
  App -> DB : SELECT * FROM products
  DB --> App : Product list
  App --> Browser : Updated dashboard page
else Invalid input
  App --> Browser : Re-render form with error messages
end
@enduml
```

## 3. Activity Diagram

```plantuml
@startuml
start
:Open catalogue page;
:Load products from database;

if (Search keyword entered?) then (yes)
  :Filter by name or category;
else (no)
  :Show all products;
endif

if (Category selected?) then (yes)
  :Apply category filter;
else (no)
  :Keep current list;
endif

:Display matching products;

if (User selects product?) then (yes)
  :Open product details page;
  :Display full product information;
else (no)
  :Stay on catalogue page;
endif

stop
@enduml
```

## 4. Conceptual Class Diagram

```plantuml
@startuml
title Conceptual Class Diagram

class Product {
  +id: int
  +name: string
  +category: string
  +description: string
  +price: float
  +image_url: string
  +stock_quantity: int
}

class Admin {
  +id: int
  +username: string
  +password_hash: string
}

class User {
  +id: int
  +username: string
  +password_hash: string
}

class CatalogueController {
  +home()
  +catalogue()
  +product_details(product_id)
  +register()
  +customer_login()
  +admin_login()
  +admin_dashboard()
  +add_product()
  +edit_product(product_id)
  +delete_product(product_id)
}

class DatabaseManager {
  +get_db()
  +query_db(query, params, one)
  +initialize_database()
  +seed_admin()
  +seed_products()
}

CatalogueController --> Product : manages/views
CatalogueController --> Admin : authenticates
CatalogueController --> User : registers/authenticates
DatabaseManager --> Product : stores
DatabaseManager --> Admin : stores
DatabaseManager --> User : stores
CatalogueController --> DatabaseManager : uses
@enduml
```

## 5. State Machine Diagram

```plantuml
@startuml
title Product Lifecycle State Machine

[*] --> Created
Created --> Available : admin adds valid product
Available --> Updated : admin edits product
Updated --> Available : save changes
Available --> OutOfStock : stock quantity becomes 0
OutOfStock --> Available : admin increases stock
Available --> Deleted : admin deletes product
OutOfStock --> Deleted : admin deletes product
Deleted --> [*]
@enduml
```
