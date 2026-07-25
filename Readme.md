# FastAPI Authentication & Authorization using JWT

---

# Table of Contents

1. Introduction
2. Authentication
3. Authorization
4. Session Authentication
5. JWT Authentication
6. Advantages of JWT
7. JWT Flow
8. JWT Structure
9. JWT Expiration
10. FastAPI JWT Workflow
11. FastAPI Project Structure
12. Responsibilities of Each File
13. Complete Request Flow

---

# Introduction

When building any real-world application such as:

- Blogging Website
- E-commerce Website
- Banking Application
- Hospital Management
- Social Media Platform

we cannot allow every user to access every resource.

For example:

- Only registered users should create blogs.
- Only the owner should update their blog.
- Only the admin should delete users.

To achieve this, we use:

- **Authentication**
- **Authorization**

---

# Authentication

Authentication answers the question:

> **Who is the user?**

Example

```
Email:
ram@gmail.com

Password:
123456
```

Server verifies the credentials.

If they are correct:

```
"You are Ramanjan."
```

Authentication **only verifies identity.**

---

# Authorization

Authorization answers the question:

> **What is the user allowed to do?**

Example

### Admin

- Create Blog
- Update Blog
- Delete Blog
- Read Blog

### Normal User

- Read Blog
- Create Own Blog
- Update Own Blog
- Cannot Delete Other Users' Blogs

Authentication always comes **before** Authorization.

```
Authentication
        ↓
Authorization
```

---

# Session Authentication

Traditional web applications use **Sessions**.

```
Client

↓

Login

↓

Server

↓

Creates Session

↓

Stores Session

↓

Returns Session ID

↓

Client sends Session ID

↓

Server checks Session
```

## Problems

- Server stores every user's session.
- Memory usage increases.
- Harder to scale.

Example

```
1 Million Users

↓

1 Million Sessions Stored
```

---

# JWT Authentication

JWT stands for

> **JSON Web Token**

Instead of storing sessions on the server,

the server generates a signed token.

```
Client

↓

Login

↓

Server generates Token

↓

Client stores Token

↓

Every request sends Token

↓

Server validates Token

↓

Return Response
```

The server does **not** store session information.

This makes JWT **Stateless Authentication**.

---

# Why JWT?

Advantages

- Stateless
- Faster
- Scalable
- Secure
- Perfect for REST APIs
- Used by Mobile Apps
- Used by React
- Used by Angular
- Used by Flutter

---

# JWT Flow

```
Register
     │
     ▼
Store User in MongoDB
     │
     ▼
Login
     │
     ▼
Verify Email
     │
     ▼
Verify Password
     │
     ▼
Generate JWT
     │
     ▼
Return Token
     │
     ▼
Client Stores Token
     │
     ▼
Authorization Header

Bearer eyJhbGc....

     │
     ▼
Protected API
     │
     ▼
Verify JWT
     │
     ▼
Return Response
```

---

# Authorization Header

Every protected request contains

```
Authorization

Bearer eyJhbGc...
```

Here

```
Bearer
```

is the authentication scheme.

The token follows it.

---

# JWT Structure

JWT contains three parts.

```
Header

.

Payload

.

Signature
```

Looks like

```
xxxxx.yyyyy.zzzzz
```

---

# Header

Contains information about the token.

Example

```json
{
    "alg":"HS256",
    "typ":"JWT"
}
```

### Meaning

- alg → Algorithm
- typ → Token Type

---

# Payload

Contains **Claims**

Claims are information about the logged-in user.

Example

```json
{
    "sub":"ram@gmail.com",
    "role":"admin",
    "exp":1753450000
}
```

### Common Claims

#### sub

Subject

Usually stores

- User ID
- Email

#### exp

Expiration Time

#### iat

Issued At

#### nbf

Not Before

---

# Signature

Generated using

```
SECRET_KEY
```

The signature ensures

- Token has not been modified.
- Payload is trusted.
- User cannot change the token manually.

---

# JWT Expiration

Every JWT has an expiration time.

Example

Current Time

```
10:00 AM
```

Expires After

```
30 Minutes
```

Expires At

```
10:30 AM
```

If the token expires,

Server returns

```
401 Unauthorized
```

---

# FastAPI JWT Workflow

## Register

```
Client

↓

POST /register

↓

Validate Data

↓

Hash Password

↓

Store User

↓

MongoDB
```

---

## Login

```
Client

↓

POST /login

↓

Find User

↓

Verify Password

↓

Generate JWT

↓

Return Token
```

---

## Protected API

```
Client

↓

Authorization

Bearer Token

↓

Verify Token

↓

Return Data
```

---

# FastAPI Project Structure

```
project/

│
├── main.py
│
├── config/
│   ├── config.py
│   └── database.py
│
├── auth/
│   ├── hashing.py
│   ├── jwt_handler.py
│   └── oauth2.py
│
├── models/
│   ├── blog.py
│   └── user.py
│
├── routes/
│   ├── auth.py
│   └── blog.py
│
├── serializer/
│
└── .env
```

---

# Responsibilities of Each File

## .env

Stores sensitive configuration.

```env
SECRET_KEY=********

ALGORITHM=HS256

TOKEN_EXPIRE_MINUTES=30

DB_CONNECTION=...

DB_NAME=myblogs
```

---

## config.py

Loads configuration from `.env`.

Example

```python
settings.SECRET_KEY

settings.ALGORITHM

settings.DB_CONNECTION

settings.DB_NAME
```

---

## database.py

Creates the MongoDB connection.

```python
client = MongoClient(...)

db = client["myblogs"]
```

Provides collections

```python
users_collection

blogs_collection
```

---

## hashing.py

Responsible only for password hashing.

Functions

```python
hash_password()

verify_password()
```

Flow

```
Password

↓

Hash Password

↓

Store Hash
```

During Login

```
Entered Password

↓

Compare Hash

↓

True / False
```

---

## jwt_handler.py

Responsible only for JWT.

Functions

```python
create_access_token()

verify_token()
```

### create_access_token()

- Creates JWT
- Adds Expiration
- Signs Token

### verify_token()

- Decodes JWT
- Verifies Signature
- Checks Expiration
- Returns Payload

---

## oauth2.py

Responsible for extracting the JWT from incoming requests.

Example Request

```
Authorization

Bearer eyJhbGc...
```

FastAPI automatically extracts

```
eyJhbGc...
```

and passes it to your application.

It is also used to create reusable dependencies like

```python
get_current_user()
```

---

## auth.py

Contains authentication endpoints.

```
POST /register

POST /login
```

### Register Flow

```
Receive User

↓

Check Email Exists

↓

Hash Password

↓

Store User

↓

Return Success
```

### Login Flow

```
Receive Credentials

↓

Find User

↓

Verify Password

↓

Generate JWT

↓

Return Token
```

---

# Complete Authentication Flow

```
                REGISTER
                    │
                    ▼
            POST /register
                    │
                    ▼
             Hash Password
                    │
                    ▼
               Save User
                    │
                    ▼
               MongoDB


                  LOGIN
                    │
                    ▼
             POST /login
                    │
                    ▼
          Verify Credentials
                    │
                    ▼
           Generate JWT
                    │
                    ▼
          Return Access Token


            PROTECTED REQUEST
                    │
                    ▼
Authorization: Bearer <token>
                    │
                    ▼
oauth2.py extracts token
                    │
                    ▼
jwt_handler.py verifies token
                    │
                    ▼
Fetch Current User
                    │
                    ▼
Execute Protected Route
                    │
                    ▼
Return Response
```

---

# Summary

- **Authentication** → Verifies **who the user is**.
- **Authorization** → Determines **what the user is allowed to do**.
- **JWT (JSON Web Token)** enables stateless authentication by carrying signed user information.
- After login, the server generates a JWT and returns it to the client.
- The client includes the JWT in the `Authorization: Bearer <token>` header for every protected request.
- FastAPI extracts the token using `OAuth2PasswordBearer`, verifies it, and identifies the current user before allowing access to protected endpoints.
- Passwords are **never stored in plain text**; they are hashed using **bcrypt** and verified during login.
- Separating responsibilities into files such as `hashing.py`, `jwt_handler.py`, `oauth2.py`, and `auth.py` makes the project modular, maintainable, and follows production-level FastAPI best practices.