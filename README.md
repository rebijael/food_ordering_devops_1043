# Online Food Ordering System
## Monolithic Architecture using Python Flask and SQLite

## 1. Project Overview

The Online Food Ordering System is a web-based application designed to simplify the process of ordering food online. It allows customers to browse restaurants, explore food menus, add items to a shopping cart, place orders, select payment methods and track deliveries.

The project is developed using Python Flask as the backend framework and SQLite as the database. It follows a **Monolithic Architecture**, where all application modules are integrated into a single application and share a common database.

This project is developed as part of a DevOps Laboratory assignment to demonstrate web application development, database integration, software architecture and DevOps practices.

## 2. Features

The application consists of eight major modules:

| Module | Description |
|---|---|
| User Management | Handles customer registration, login and profile management. |
| Restaurant Management | Displays and manages restaurant information. |
| Menu Management | Manages food items, descriptions and prices. |
| Shopping Cart | Allows customers to add, remove and update food quantities. |
| Order Management | Handles order placement, total calculation and order ID generation. |
| Payment Management | Provides simulated UPI and Cash on Delivery options. |
| Order Tracking | Displays order progress and status updates. |
| Delivery Management | Manages delivery assignments and delivery status. |

## 3. Technology Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### DevOps Tools
- **Git:** Version control and source code management.
- **GitHub:** Remote repository hosting.
- **Docker:** Application containerization.
- **GitHub Actions:** Workflow automation and continuous integration.

## 4. System Architecture

The project follows **Monolithic Architecture**.

In this architecture, all major application functionalities are developed and maintained within a single application rather than being deployed as independent services.

The system consists of three primary layers:

### 4.1 Presentation Layer
- Developed using HTML, CSS and JavaScript.
- Provides the user interface.
- Allows customers to interact with the application.

### 4.2 Application Layer
- Developed using Python Flask.
- Handles HTTP requests and application logic.
- Processes user registration, restaurant details, cart operations, orders, payments and delivery updates.

### 4.3 Database Layer
- Uses SQLite for data storage.
- Maintains customer, restaurant, menu, cart, order, payment and delivery records.

### 4.4 Request Processing Flow

1. The user interacts with the application through a web browser.
2. The browser sends a request to the Flask application.
3. Flask processes the request and performs the required operation.
4. The application communicates with the SQLite database.
5. The database returns the requested information or confirms the update.
6. Flask sends the response back to the browser.

All modules operate within the same application and use a shared database.

## 5. Project Structure

```text
food-ordering-monolithic/
│
├── monolithic_app/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   │
│   ├── database/
│   │   └── food_ordering.db
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── menu.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   └── ...
│   │
│   └── static/
│       ├── style.css
│       ├── script.js
│       └── images/
│
└── .github/
    └── workflows/
        └── ci.yml
```

*Note: The structure represents the main application files. Additional templates and workflow files may be included depending on the implementation.*

## 6. Installation and Setup

Follow the steps below to run the application locally.

### Step 1: Clone the Repository

```bash
git clone # Online Food Ordering System
## Monolithic Architecture using Python Flask and SQLite

## 1. Project Overview

The Online Food Ordering System is a web-based application designed to simplify the process of ordering food online. It allows customers to browse restaurants, explore food menus, add items to a shopping cart, place orders, select payment methods and track deliveries.

The project is developed using Python Flask as the backend framework and SQLite as the database. It follows a **Monolithic Architecture**, where all application modules are integrated into a single application and share a common database.

This project is developed as part of a DevOps Laboratory assignment to demonstrate web application development, database integration, software architecture and DevOps practices.

## 2. Features

The application consists of eight major modules:

| Module | Description |
|---|---|
| User Management | Handles customer registration, login and profile management. |
| Restaurant Management | Displays and manages restaurant information. |
| Menu Management | Manages food items, descriptions and prices. |
| Shopping Cart | Allows customers to add, remove and update food quantities. |
| Order Management | Handles order placement, total calculation and order ID generation. |
| Payment Management | Provides simulated UPI and Cash on Delivery options. |
| Order Tracking | Displays order progress and status updates. |
| Delivery Management | Manages delivery assignments and delivery status. |

## 3. Technology Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### DevOps Tools
- **Git:** Version control and source code management.
- **GitHub:** Remote repository hosting.
- **Docker:** Application containerization.
- **GitHub Actions:** Workflow automation and continuous integration.

## 4. System Architecture

The project follows **Monolithic Architecture**.

In this architecture, all major application functionalities are developed and maintained within a single application rather than being deployed as independent services.

The system consists of three primary layers:

### 4.1 Presentation Layer
- Developed using HTML, CSS and JavaScript.
- Provides the user interface.
- Allows customers to interact with the application.

### 4.2 Application Layer
- Developed using Python Flask.
- Handles HTTP requests and application logic.
- Processes user registration, restaurant details, cart operations, orders, payments and delivery updates.

### 4.3 Database Layer
- Uses SQLite for data storage.
- Maintains customer, restaurant, menu, cart, order, payment and delivery records.

### 4.4 Request Processing Flow

1. The user interacts with the application through a web browser.
2. The browser sends a request to the Flask application.
3. Flask processes the request and performs the required operation.
4. The application communicates with the SQLite database.
5. The database returns the requested information or confirms the update.
6. Flask sends the response back to the browser.

All modules operate within the same application and use a shared database.

## 5. Project Structure

```text
food-ordering-monolithic/
│
├── monolithic_app/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   │
│   ├── database/
│   │   └── food_ordering.db
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── menu.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   └── ...
│   │
│   └── static/
│       ├── style.css
│       ├── script.js
│       └── images/
│
└── .github/
    └── workflows/
        └── ci.yml
```

*Note: The structure represents the main application files. Additional templates and workflow files may be included depending on the implementation.*

## 6. Installation and Setup

Follow the steps below to run the application locally.

### Step 1: Clone the Repository

```bash
git clone # Online Food Ordering System
## Monolithic Architecture using Python Flask and SQLite

## 1. Project Overview

The Online Food Ordering System is a web-based application designed to simplify the process of ordering food online. It allows customers to browse restaurants, explore food menus, add items to a shopping cart, place orders, select payment methods and track deliveries.

The project is developed using Python Flask as the backend framework and SQLite as the database. It follows a **Monolithic Architecture**, where all application modules are integrated into a single application and share a common database.

This project is developed as part of a DevOps Laboratory assignment to demonstrate web application development, database integration, software architecture and DevOps practices.

## 2. Features

The application consists of eight major modules:

| Module | Description |
|---|---|
| User Management | Handles customer registration, login and profile management. |
| Restaurant Management | Displays and manages restaurant information. |
| Menu Management | Manages food items, descriptions and prices. |
| Shopping Cart | Allows customers to add, remove and update food quantities. |
| Order Management | Handles order placement, total calculation and order ID generation. |
| Payment Management | Provides simulated UPI and Cash on Delivery options. |
| Order Tracking | Displays order progress and status updates. |
| Delivery Management | Manages delivery assignments and delivery status. |

## 3. Technology Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### DevOps Tools
- **Git:** Version control and source code management.
- **GitHub:** Remote repository hosting.
- **Docker:** Application containerization.
- **GitHub Actions:** Workflow automation and continuous integration.

## 4. System Architecture

The project follows **Monolithic Architecture**.

In this architecture, all major application functionalities are developed and maintained within a single application rather than being deployed as independent services.

The system consists of three primary layers:

### 4.1 Presentation Layer
- Developed using HTML, CSS and JavaScript.
- Provides the user interface.
- Allows customers to interact with the application.

### 4.2 Application Layer
- Developed using Python Flask.
- Handles HTTP requests and application logic.
- Processes user registration, restaurant details, cart operations, orders, payments and delivery updates.

### 4.3 Database Layer
- Uses SQLite for data storage.
- Maintains customer, restaurant, menu, cart, order, payment and delivery records.

### 4.4 Request Processing Flow

1. The user interacts with the application through a web browser.
2. The browser sends a request to the Flask application.
3. Flask processes the request and performs the required operation.
4. The application communicates with the SQLite database.
5. The database returns the requested information or confirms the update.
6. Flask sends the response back to the browser.

All modules operate within the same application and use a shared database.

## 5. Project Structure

```text
food-ordering-monolithic/
│
├── monolithic_app/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   │
│   ├── database/
│   │   └── food_ordering.db
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── menu.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   └── ...
│   │
│   └── static/
│       ├── style.css
│       ├── script.js
│       └── images/
│
└── .github/
    └── workflows/
        └── ci.yml
```

*Note: The structure represents the main application files. Additional templates and workflow files may be included depending on the implementation.*

## 6. Installation and Setup

Follow the steps below to run the application locally.

### Step 1: Clone the Repository

```bash
git clone # Online Food Ordering System
## Monolithic Architecture using Python Flask and SQLite

## 1. Project Overview

The Online Food Ordering System is a web-based application designed to simplify the process of ordering food online. It allows customers to browse restaurants, explore food menus, add items to a shopping cart, place orders, select payment methods and track deliveries.

The project is developed using Python Flask as the backend framework and SQLite as the database. It follows a **Monolithic Architecture**, where all application modules are integrated into a single application and share a common database.

This project is developed as part of a DevOps Laboratory assignment to demonstrate web application development, database integration, software architecture and DevOps practices.

## 2. Features

The application consists of eight major modules:

| Module | Description |
|---|---|
| User Management | Handles customer registration, login and profile management. |
| Restaurant Management | Displays and manages restaurant information. |
| Menu Management | Manages food items, descriptions and prices. |
| Shopping Cart | Allows customers to add, remove and update food quantities. |
| Order Management | Handles order placement, total calculation and order ID generation. |
| Payment Management | Provides simulated UPI and Cash on Delivery options. |
| Order Tracking | Displays order progress and status updates. |
| Delivery Management | Manages delivery assignments and delivery status. |

## 3. Technology Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### DevOps Tools
- **Git:** Version control and source code management.
- **GitHub:** Remote repository hosting.
- **Docker:** Application containerization.
- **GitHub Actions:** Workflow automation and continuous integration.

## 4. System Architecture

The project follows **Monolithic Architecture**.

In this architecture, all major application functionalities are developed and maintained within a single application rather than being deployed as independent services.

The system consists of three primary layers:

### 4.1 Presentation Layer
- Developed using HTML, CSS and JavaScript.
- Provides the user interface.
- Allows customers to interact with the application.

### 4.2 Application Layer
- Developed using Python Flask.
- Handles HTTP requests and application logic.
- Processes user registration, restaurant details, cart operations, orders, payments and delivery updates.

### 4.3 Database Layer
- Uses SQLite for data storage.
- Maintains customer, restaurant, menu, cart, order, payment and delivery records.

### 4.4 Request Processing Flow

1. The user interacts with the application through a web browser.
2. The browser sends a request to the Flask application.
3. Flask processes the request and performs the required operation.
4. The application communicates with the SQLite database.
5. The database returns the requested information or confirms the update.
6. Flask sends the response back to the browser.

All modules operate within the same application and use a shared database.

## 5. Project Structure

```text
food-ordering-monolithic/
│
├── monolithic_app/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   │
│   ├── database/
│   │   └── food_ordering.db
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── menu.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   └── ...
│   │
│   └── static/
│       ├── style.css
│       ├── script.js
│       └── images/
│
└── .github/
    └── workflows/
        └── ci.yml
```

*Note: The structure represents the main application files. Additional templates and workflow files may be included depending on the implementation.*

## 6. Installation and Setup

Follow the steps below to run the application locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/rebijael/food_ordering_devops_1043.git
```

### Step 2: Navigate to the Application Directory

```bash
cd food-ordering-monolithic/monolithic_app
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Access the Application

Open the following address in a web browser:

```text
http://127.0.0.1:5000
```

The application should now be accessible locally.

## 7. Docker Implementation

Docker is used to package the application and its dependencies into a container.

Build the Docker image:

```bash
docker build -t food-ordering-app .
```

Run the container:

```bash
docker run -p 5000:5000 food-ordering-app
```

Access the application through:

```text
http://localhost:5000
```

The Docker commands should be executed from the directory containing the Dockerfile.

## 8. CI/CD with GitHub Actions

GitHub Actions can be used to automate the project's development workflow.

The workflow can be configured to perform the following operations:

1. Trigger automatically when code is pushed to GitHub.
2. Set up the required Python environment.
3. Install project dependencies.
4. Execute automated tests.
5. Build the Docker image.

This process helps identify errors and maintain consistency during application development.

## 9. Database Design

SQLite is used as the shared database for the application.

The major database tables include:

| Table Name | Description |
|---|---|
| users | Stores customer and administrator information. |
| restaurants | Stores restaurant details. |
| menu | Stores food items and their prices. |
| cart | Stores selected food items and quantities. |
| orders | Stores customer order information and status. |
| order_items | Stores individual items associated with an order. |
| payments | Stores payment methods and payment status. |
| order_tracking | Stores order status updates. |
| deliveries | Stores delivery personnel and delivery information. |

Primary keys uniquely identify records, while foreign keys establish relationships between related tables.

## 10. Testing

The following test cases can be used to verify the application's functionality.

| Test Case | Expected Result |
|---|---|
| Customer Registration | A new customer account should be created. |
| Customer Login | Valid credentials should allow access. |
| Restaurant Display | Available restaurants should be displayed. |
| Menu Display | Food items and prices should be displayed. |
| Add to Cart | Selected food items should be added to the cart. |
| Place Order | An order should be created with the correct total. |
| Payment Selection | The selected payment method should be recorded. |
| Order Tracking | The current order status should be displayed. |
| Delivery Assignment | Delivery personnel should be assigned to an order. |
| Docker Build | The Docker image should be created successfully. |
| GitHub Actions | The configured workflow should execute successfully. |

## 11. Advantages

- All major functionalities are integrated into a single application.
- Centralized database management.
- Simple development and maintenance for a small-scale application.
- Direct communication between application modules.
- Easier implementation and demonstration.
- Provides practical exposure to DevOps tools and practices.
- Allows future expansion with additional functionalities.

## 12. Limitations and Future Enhancements

The current application is primarily developed for academic demonstration. Payment processing is simulated, and delivery updates do not use live GPS tracking.

Possible future enhancements include:

- Integration with real payment gateways.
- Live delivery tracking using GPS.
- Email and SMS notifications.
- Improved administrator access control.
- Automated unit and integration testing.
- Cloud-based application deployment.
- Database backup and monitoring.

## 13. Learning Outcomes

This project provides practical understanding of:

- Implementation of Monolithic Architecture.
- Development of web applications using Flask.
- Integration of SQLite with Python.
- Database operations and relationships.
- Version control using Git.
- Repository management using GitHub.
- Application containerization using Docker.
- Workflow automation using GitHub Actions.

## 14. Conclusion

The Online Food Ordering System demonstrates the development of a web-based application using Python Flask and SQLite. It integrates eight major modules covering customer management, restaurant information, food menus, cart operations, order processing, payments, order tracking and delivery management.

By following Monolithic Architecture, all functionalities are maintained within a single application and connected through a shared database.

The project also introduces essential DevOps practices through Git, GitHub, Docker and GitHub Actions. Overall, it provides practical experience in application development, database integration, software architecture and DevOps workflow management.

---

**Project Title:** Online Food Ordering System  
**Architecture:** Monolithic Architecture  
**Backend Framework:** Python Flask  
**Database:** SQLite  
**Project Domain:** Web Application Development  
**Project Type:** DevOps Laboratory Assignment
```

### Step 2: Navigate to the Application Directory

```bash
cd food-ordering-monolithic/monolithic_app
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Access the Application

Open the following address in a web browser:

```text
http://127.0.0.1:5000
```

The application should now be accessible locally.

## 7. Docker Implementation

Docker is used to package the application and its dependencies into a container.

Build the Docker image:

```bash
docker build -t food-ordering-app .
```

Run the container:

```bash
docker run -p 5000:5000 food-ordering-app
```

Access the application through:

```text
http://localhost:5000
```

The Docker commands should be executed from the directory containing the Dockerfile.

## 8. CI/CD with GitHub Actions

GitHub Actions can be used to automate the project's development workflow.

The workflow can be configured to perform the following operations:

1. Trigger automatically when code is pushed to GitHub.
2. Set up the required Python environment.
3. Install project dependencies.
4. Execute automated tests.
5. Build the Docker image.

This process helps identify errors and maintain consistency during application development.

## 9. Database Design

SQLite is used as the shared database for the application.

The major database tables include:

| Table Name | Description |
|---|---|
| users | Stores customer and administrator information. |
| restaurants | Stores restaurant details. |
| menu | Stores food items and their prices. |
| cart | Stores selected food items and quantities. |
| orders | Stores customer order information and status. |
| order_items | Stores individual items associated with an order. |
| payments | Stores payment methods and payment status. |
| order_tracking | Stores order status updates. |
| deliveries | Stores delivery personnel and delivery information. |

Primary keys uniquely identify records, while foreign keys establish relationships between related tables.

## 10. Testing

The following test cases can be used to verify the application's functionality.

| Test Case | Expected Result |
|---|---|
| Customer Registration | A new customer account should be created. |
| Customer Login | Valid credentials should allow access. |
| Restaurant Display | Available restaurants should be displayed. |
| Menu Display | Food items and prices should be displayed. |
| Add to Cart | Selected food items should be added to the cart. |
| Place Order | An order should be created with the correct total. |
| Payment Selection | The selected payment method should be recorded. |
| Order Tracking | The current order status should be displayed. |
| Delivery Assignment | Delivery personnel should be assigned to an order. |
| Docker Build | The Docker image should be created successfully. |
| GitHub Actions | The configured workflow should execute successfully. |

## 11. Advantages

- All major functionalities are integrated into a single application.
- Centralized database management.
- Simple development and maintenance for a small-scale application.
- Direct communication between application modules.
- Easier implementation and demonstration.
- Provides practical exposure to DevOps tools and practices.
- Allows future expansion with additional functionalities.

## 12. Limitations and Future Enhancements

The current application is primarily developed for academic demonstration. Payment processing is simulated, and delivery updates do not use live GPS tracking.

Possible future enhancements include:

- Integration with real payment gateways.
- Live delivery tracking using GPS.
- Email and SMS notifications.
- Improved administrator access control.
- Automated unit and integration testing.
- Cloud-based application deployment.
- Database backup and monitoring.

## 13. Learning Outcomes

This project provides practical understanding of:

- Implementation of Monolithic Architecture.
- Development of web applications using Flask.
- Integration of SQLite with Python.
- Database operations and relationships.
- Version control using Git.
- Repository management using GitHub.
- Application containerization using Docker.
- Workflow automation using GitHub Actions.

## 14. Conclusion

The Online Food Ordering System demonstrates the development of a web-based application using Python Flask and SQLite. It integrates eight major modules covering customer management, restaurant information, food menus, cart operations, order processing, payments, order tracking and delivery management.

By following Monolithic Architecture, all functionalities are maintained within a single application and connected through a shared database.

The project also introduces essential DevOps practices through Git, GitHub, Docker and GitHub Actions. Overall, it provides practical experience in application development, database integration, software architecture and DevOps workflow management.

---

**Project Title:** Online Food Ordering System  
**Architecture:** Monolithic Architecture  
**Backend Framework:** Python Flask  
**Database:** SQLite  
**Project Domain:** Web Application Development  
**Project Type:** DevOps Laboratory Assignment
```

### Step 2: Navigate to the Application Directory

```bash
cd food-ordering-monolithic/monolithic_app
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Access the Application

Open the following address in a web browser:

```text
http://127.0.0.1:5000
```

The application should now be accessible locally.

## 7. Docker Implementation

Docker is used to package the application and its dependencies into a container.

Build the Docker image:

```bash
docker build -t food-ordering-app .
```

Run the container:

```bash
docker run -p 5000:5000 food-ordering-app
```

Access the application through:

```text
http://localhost:5000
```

The Docker commands should be executed from the directory containing the Dockerfile.

## 8. CI/CD with GitHub Actions

GitHub Actions can be used to automate the project's development workflow.

The workflow can be configured to perform the following operations:

1. Trigger automatically when code is pushed to GitHub.
2. Set up the required Python environment.
3. Install project dependencies.
4. Execute automated tests.
5. Build the Docker image.

This process helps identify errors and maintain consistency during application development.

## 9. Database Design

SQLite is used as the shared database for the application.

The major database tables include:

| Table Name | Description |
|---|---|
| users | Stores customer and administrator information. |
| restaurants | Stores restaurant details. |
| menu | Stores food items and their prices. |
| cart | Stores selected food items and quantities. |
| orders | Stores customer order information and status. |
| order_items | Stores individual items associated with an order. |
| payments | Stores payment methods and payment status. |
| order_tracking | Stores order status updates. |
| deliveries | Stores delivery personnel and delivery information. |

Primary keys uniquely identify records, while foreign keys establish relationships between related tables.

## 10. Testing

The following test cases can be used to verify the application's functionality.

| Test Case | Expected Result |
|---|---|
| Customer Registration | A new customer account should be created. |
| Customer Login | Valid credentials should allow access. |
| Restaurant Display | Available restaurants should be displayed. |
| Menu Display | Food items and prices should be displayed. |
| Add to Cart | Selected food items should be added to the cart. |
| Place Order | An order should be created with the correct total. |
| Payment Selection | The selected payment method should be recorded. |
| Order Tracking | The current order status should be displayed. |
| Delivery Assignment | Delivery personnel should be assigned to an order. |
| Docker Build | The Docker image should be created successfully. |
| GitHub Actions | The configured workflow should execute successfully. |

## 11. Advantages

- All major functionalities are integrated into a single application.
- Centralized database management.
- Simple development and maintenance for a small-scale application.
- Direct communication between application modules.
- Easier implementation and demonstration.
- Provides practical exposure to DevOps tools and practices.
- Allows future expansion with additional functionalities.

## 12. Limitations and Future Enhancements

The current application is primarily developed for academic demonstration. Payment processing is simulated, and delivery updates do not use live GPS tracking.

Possible future enhancements include:

- Integration with real payment gateways.
- Live delivery tracking using GPS.
- Email and SMS notifications.
- Improved administrator access control.
- Automated unit and integration testing.
- Cloud-based application deployment.
- Database backup and monitoring.

## 13. Learning Outcomes

This project provides practical understanding of:

- Implementation of Monolithic Architecture.
- Development of web applications using Flask.
- Integration of SQLite with Python.
- Database operations and relationships.
- Version control using Git.
- Repository management using GitHub.
- Application containerization using Docker.
- Workflow automation using GitHub Actions.

## 14. Conclusion

The Online Food Ordering System demonstrates the development of a web-based application using Python Flask and SQLite. It integrates eight major modules covering customer management, restaurant information, food menus, cart operations, order processing, payments, order tracking and delivery management.

By following Monolithic Architecture, all functionalities are maintained within a single application and connected through a shared database.

The project also introduces essential DevOps practices through Git, GitHub, Docker and GitHub Actions. Overall, it provides practical experience in application development, database integration, software architecture and DevOps workflow management.

---

**Project Title:** Online Food Ordering System  
**Architecture:** Monolithic Architecture  
**Backend Framework:** Python Flask  
**Database:** SQLite  
**Project Domain:** Web Application Development  
**Project Type:** DevOps Laboratory Assignment
```

### Step 2: Navigate to the Application Directory

```bash
cd food-ordering-monolithic/monolithic_app
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Access the Application

Open the following address in a web browser:

```text
http://127.0.0.1:5000
```

The application should now be accessible locally.

## 7. Docker Implementation

Docker is used to package the application and its dependencies into a container.

Build the Docker image:

```bash
docker build -t food-ordering-app .
```

Run the container:

```bash
docker run -p 5000:5000 food-ordering-app
```

Access the application through:

```text
http://localhost:5000
```

The Docker commands should be executed from the directory containing the Dockerfile.

## 8. CI/CD with GitHub Actions

GitHub Actions can be used to automate the project's development workflow.

The workflow can be configured to perform the following operations:

1. Trigger automatically when code is pushed to GitHub.
2. Set up the required Python environment.
3. Install project dependencies.
4. Execute automated tests.
5. Build the Docker image.

This process helps identify errors and maintain consistency during application development.

## 9. Database Design

SQLite is used as the shared database for the application.

The major database tables include:

| Table Name | Description |
|---|---|
| users | Stores customer and administrator information. |
| restaurants | Stores restaurant details. |
| menu | Stores food items and their prices. |
| cart | Stores selected food items and quantities. |
| orders | Stores customer order information and status. |
| order_items | Stores individual items associated with an order. |
| payments | Stores payment methods and payment status. |
| order_tracking | Stores order status updates. |
| deliveries | Stores delivery personnel and delivery information. |

Primary keys uniquely identify records, while foreign keys establish relationships between related tables.

## 10. Testing

The following test cases can be used to verify the application's functionality.

| Test Case | Expected Result |
|---|---|
| Customer Registration | A new customer account should be created. |
| Customer Login | Valid credentials should allow access. |
| Restaurant Display | Available restaurants should be displayed. |
| Menu Display | Food items and prices should be displayed. |
| Add to Cart | Selected food items should be added to the cart. |
| Place Order | An order should be created with the correct total. |
| Payment Selection | The selected payment method should be recorded. |
| Order Tracking | The current order status should be displayed. |
| Delivery Assignment | Delivery personnel should be assigned to an order. |
| Docker Build | The Docker image should be created successfully. |
| GitHub Actions | The configured workflow should execute successfully. |

## 11. Advantages

- All major functionalities are integrated into a single application.
- Centralized database management.
- Simple development and maintenance for a small-scale application.
- Direct communication between application modules.
- Easier implementation and demonstration.
- Provides practical exposure to DevOps tools and practices.
- Allows future expansion with additional functionalities.

## 12. Limitations and Future Enhancements

The current application is primarily developed for academic demonstration. Payment processing is simulated, and delivery updates do not use live GPS tracking.

Possible future enhancements include:

- Integration with real payment gateways.
- Live delivery tracking using GPS.
- Email and SMS notifications.
- Improved administrator access control.
- Automated unit and integration testing.
- Cloud-based application deployment.
- Database backup and monitoring.

## 13. Learning Outcomes

This project provides practical understanding of:

- Implementation of Monolithic Architecture.
- Development of web applications using Flask.
- Integration of SQLite with Python.
- Database operations and relationships.
- Version control using Git.
- Repository management using GitHub.
- Application containerization using Docker.
- Workflow automation using GitHub Actions.

## 14. Conclusion

The Online Food Ordering System demonstrates the development of a web-based application using Python Flask and SQLite. It integrates eight major modules covering customer management, restaurant information, food menus, cart operations, order processing, payments, order tracking and delivery management.

By following Monolithic Architecture, all functionalities are maintained within a single application and connected through a shared database.

The project also introduces essential DevOps practices through Git, GitHub, Docker and GitHub Actions. Overall, it provides practical experience in application development, database integration, software architecture and DevOps workflow management.

---

**Project Title:** Online Food Ordering System  
**Architecture:** Monolithic Architecture  
**Backend Framework:** Python Flask  
**Database:** SQLite  
**Project Domain:** Web Application Development  
**Project Type:** DevOps Laboratory Assignment
