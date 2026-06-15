# Software Engineer Technical Assessment

## Candidate

**Adam Si Thu Thet Naing**

---

## Assessment Overview

This repository contains solutions for the Software Engineer Technical Assessment, including:

### Section A: SDLC & Software Development Fundamentals

- Software Development Life Cycle (SDLC)
- Agile vs Waterfall Methodologies
- Version Control Systems & Branching Strategies
- Continuous Integration & Continuous Deployment (CI/CD)
- Testing Strategies

### Section B: Python Development

- Native Data Structures
- Decorators
- List Comprehensions vs Generator Expressions
- Synchronous vs Asynchronous Programming

### Practical Coding Exercises

- Python Exercise 1: User Sorting Handler
- Python Exercise 2: Flask Task Manager API

### Section D: Node.js & Backend Development

- Node.js Event Loop
- Express Middleware
- SQL vs NoSQL
- RESTful API Design
- JWT Authentication

### Node.js Coding Exercise

- User Registration API (TypeScript + Express)

---

# Repository Structure

```text
technical_assessment/
│
├── index.html
├── styles.css
├── python_exercise_1.py
├── python_exercise_2.py
├── nodejs_user_registration.ts
├── requirements.txt
├── package.json
├── tsconfig.json
├── Dockerfile.flask
├── Dockerfile.node
├── docker-compose.yml
├── README.md
└── .gitignore
```

---

# Requirements

## Python

- Python 3.10+
- Flask

## Node.js

- Node.js 18+
- npm

## Docker (Optional)

- Docker Desktop
- Docker Compose

---

# Running the Assessment

## View Assessment Document

Open the HTML assessment:

```bash
python3 -m http.server 8000
```

Visit:

```text
http://localhost:8000
```

---

# Python Exercise 1

## Run

```bash
python3 python_exercise_1.py
```

## Expected Output

```text
{'name': 'Sarah', 'age': 25, 'email': 'sarah@example.com'}
{'name': 'Emma', 'age': 28, 'email': 'emma@example.com'}
{'name': 'Adam', 'age': 32, 'email': 'adam@example.com'}
```

---

# Python Exercise 2 - Flask Task Manager API

## Setup Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run

```bash
python python_exercise_2.py
```

API will be available at:

```text
http://localhost:5000
```

---

## Test Endpoints

### Create Task

```bash
curl -X POST http://localhost:5000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Complete Assessment"}'
```

### Get Pending Tasks

```bash
curl http://localhost:5000/tasks/pending
```

### Mark Task Complete

```bash
curl -X PUT http://localhost:5000/tasks/1/complete
```

### Delete Task

```bash
curl -X DELETE http://localhost:5000/tasks/1
```

---

# Node.js Exercise - User Registration API

## Install Dependencies

```bash
npm install
```

## Compile TypeScript

```bash
npx tsc
```

## Run Application

```bash
node dist/nodejs_user_registration.js
```

API will be available at:

```text
http://localhost:3000
```

---

## Test User Registration

### Successful Registration

```bash
curl -X POST http://localhost:3000/api/users/register \
-H "Content-Type: application/json" \
-d '{
  "name":"Adam",
  "email":"adam@example.com",
  "password":"password123"
}'
```

### Duplicate Email

```bash
curl -X POST http://localhost:3000/api/users/register \
-H "Content-Type: application/json" \
-d '{
  "name":"Adam",
  "email":"existing@example.com",
  "password":"password123"
}'
```

### Invalid Email

```bash
curl -X POST http://localhost:3000/api/users/register \
-H "Content-Type: application/json" \
-d '{
  "name":"Adam",
  "email":"invalid-email",
  "password":"password123"
}'
```

---

# Docker Support

Build and run all services:

```bash
docker compose up --build
```

Services:

```text
Flask API : http://localhost:5001
Node API  : http://localhost:3001
```

---

# Technical Highlights

- Python Data Validation & Sorting Logic
- Object-Oriented Design (TaskManager)
- RESTful API Development
- TypeScript + Express Backend
- Input Validation & Error Handling
- Docker Containerization
- Clean Project Structure
- Production-Oriented Engineering Practices

---

Thank you for reviewing my submission.
