# API and Gateway Practices

## 1. Introduction

The Online Food Ordering System follows a microservices architecture in which multiple independent services communicate through REST APIs. An API Gateway acts as the single entry point for all client requests and forwards them to the appropriate microservice.

This approach improves modularity, security, scalability, and maintainability.

## 2. API Design Practices

The system uses RESTful APIs for communication between the frontend, API Gateway, and microservices.

### General API Guidelines

- Use HTTP methods according to their purpose.
- Use meaningful and consistent endpoint names.
- Exchange data using JSON format.
- Use appropriate HTTP status codes.
- Validate all incoming requests.
- Return clear error messages.
- Keep API responses consistent across services.

### HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Create a new resource |
| PUT | Update an existing resource |
| PATCH | Partially update a resource |
| DELETE | Remove a resource |

## 3. Microservice API Endpoints

### User Service – Port 5001

Responsible for user registration, authentication, and profile management.

| Endpoint | Method | Description |
|---|---|---|
| `/users/register` | POST | Register a new user |
| `/users/login` | POST | Authenticate a user |
| `/users/profile` | GET | Retrieve user profile |
| `/users/profile` | PUT | Update user profile |

### Restaurant Service – Port 5002

Responsible for restaurant listings and food menu management.

| Endpoint | Method | Description |
|---|---|---|
| `/restaurants` | GET | View all restaurants |
| `/restaurants/{id}` | GET | View restaurant details |
| `/restaurants/{id}/menu` | GET | View food menu |
| `/foods` | POST | Add a food item |

### Cart Service – Port 5003

Responsible for managing customer shopping carts.

| Endpoint | Method | Description |
|---|---|---|
| `/cart/{user_id}` | GET | View cart |
| `/cart/add` | POST | Add item to cart |
| `/cart/update` | PUT | Update item quantity |
| `/cart/remove/{item_id}` | DELETE | Remove item from cart |

### Order Service – Port 5004

Responsible for order placement and order history.

| Endpoint | Method | Description |
|---|---|---|
| `/orders` | POST | Place a new order |
| `/orders/{id}` | GET | View order details |
| `/orders/user/{user_id}` | GET | View order history |
| `/orders/{id}/status` | PATCH | Update order status |

### Payment Service – Port 5005

Responsible for processing payments and maintaining transaction records.

| Endpoint | Method | Description |
|---|---|---|
| `/payments` | POST | Initiate payment |
| `/payments/{id}` | GET | View payment details |
| `/payments/{id}/status` | GET | Check payment status |

### Delivery Service – Port 5006

Responsible for delivery assignment and delivery status tracking.

| Endpoint | Method | Description |
|---|---|---|
| `/deliveries` | POST | Create delivery request |
| `/deliveries/{id}` | GET | View delivery details |
| `/deliveries/{id}/status` | PATCH | Update delivery status |

## 4. API Gateway Practices

The API Gateway runs on port **5000** and serves as the central entry point for all frontend requests.

### Responsibilities

- Route incoming requests to the appropriate microservice.
- Handle authentication and authorization checks.
- Validate incoming requests.
- Manage communication between the frontend and backend services.
- Provide consistent error responses.
- Prevent direct exposure of internal microservice endpoints.

### Request Routing

| Gateway Endpoint | Target Service |
|---|---|
| `/api/users/*` | User Service – 5001 |
| `/api/restaurants/*` | Restaurant Service – 5002 |
| `/api/cart/*` | Cart Service – 5003 |
| `/api/orders/*` | Order Service – 5004 |
| `/api/payments/*` | Payment Service – 5005 |
| `/api/deliveries/*` | Delivery Service – 5006 |

## 5. Service-to-Service Communication

Microservices communicate with one another using REST API requests.

Examples:

- The Order Service retrieves cart details from the Cart Service during checkout.
- The Order Service communicates with the Payment Service to initiate payment.
- After successful order confirmation, the Order Service requests the Delivery Service to create a delivery.
- The User Service provides authentication information for protected operations.

Each service maintains its own database and accesses only its own data directly.

## 6. Security Practices

The following security practices are considered:

- Use HTTPS for secure communication in production.
- Implement password hashing instead of storing plain-text passwords.
- Use token-based authentication, such as JWT.
- Validate user permissions before accessing protected endpoints.
- Avoid exposing internal service ports publicly.
- Validate and sanitize incoming user data.
- Store sensitive payment information securely and use a trusted payment provider for real transactions.

## 7. Error Handling and HTTP Status Codes

The system uses standard HTTP status codes to communicate API results.

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created successfully |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Resource not found |
| 500 | Internal server error |
| 502 | Bad gateway |
| 503 | Service unavailable |

The API Gateway should return meaningful error responses when a microservice is unavailable or fails to process a request.

## 8. Best Practices for Reliability

- Keep each microservice independent.
- Use request timeouts when communicating between services.
- Handle service failures gracefully.
- Avoid unnecessary repeated API calls.
- Use consistent request and response formats.
- Log errors and important service activities.
- Use health-check endpoints to monitor service availability.
- Use idempotency protection for payment and order creation where appropriate.

## 9. Conclusion

Following proper API design and API Gateway practices helps maintain effective communication between the independent microservices of the Online Food Ordering System. These practices improve security, reliability, scalability, and maintainability, ensuring that the application can be extended with additional features and services in the future.
