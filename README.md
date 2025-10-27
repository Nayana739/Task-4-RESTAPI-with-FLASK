# Flask REST API – User Management

This project is a simple RESTful API built with **Flask** that allows you to manage users with full CRUD functionality: **Create(POST), Read(GET), Update(PUT), and Delete**. It uses in-memory storage and is ideal for learning API development and testing with tools like Postman.

## Features

- `GET /users` – Retrieve all users  
- `GET /users/<id>` – Retrieve a specific user  
- `POST /users` – Create a new user  
- `PUT /users/<id>` – Update an existing user  
- `DELETE /users/<id>` – Delete a user  

## Tech Stack

- **Python 3.11**
- **Flask**
- **Postman (VS Code Extension)** for API testing

## How to Run

1. Clone or download the project folder  
2. Navigate to the project directory  
3. Run the Flask app:
   ```bash
   python "FLASK APP.py"
   ```
4. Open Postman and test endpoints at:
   ```
   http://127.0.0.1:5000
   ```
## Sample Request (POST)

```json
{
  "name": "Alice",
  "email": "alice@example.com"
}
```

## Status Codes

- `200 OK` – Successful GET, PUT, DELETE  
- `201 Created` – Successful POST  
- `404 Not Found` – Invalid user ID  

## Output

<p float="left">
  <img src="POSTOUTPUT.jpg" width="300" />
  <img src="GETOUTPUT.jpg" width="300" />
  <img src="PUTOUTPUT.jpg" width="300" />
  <img src="DELETEOUTPUT.jpg" width="300" />
</p>