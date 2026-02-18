# TripTales – Django Web Application

TripTales is a Django-based web application implementing a custom user authentication system (Signup & Login) using MySQL as the database. The project demonstrates relational database modeling, ForeignKey relationships, request handling, and MVC architecture in Django.

## Features

User Registration (Signup)

User Login Authentication

ForeignKey relationship between user tables

MySQL database integration

Server-side validation

Clean MVC structure

Basic error handling

## Tech Stack

Backend: Python, Django

Database: MySQL

Frontend: HTML Templates

Architecture: MVC Pattern


## Application Architecture

The project follows Django’s layered structure:

Models → Define database schema

Controller (Views Logic) → Business logic and request handling

URLs → Route mapping

Templates → UI rendering

## Database Design

Defined in models.py 

models

### LoginVO

Stores login credentials.

Field	Type	Description
username_id	AutoField (PK)	Primary Key
username	CharField (unique)	Username
password	CharField	Password

Table Name: login_table

### SigninVO

Stores additional user details and maintains a ForeignKey relationship with LoginVO.

Field	Type	Description
username_id	AutoField (PK)	Primary Key
username	CharField	Username
email	EmailField	User email
password	CharField	Password
signin_username_id	ForeignKey	Links to LoginVO

Table Name: signin_table

#### Relationship
LoginVO (1)  ——>  (Many) SigninVO


This ensures relational integrity between authentication credentials and user profile data.

## Authentication Flow
### Signup

Defined in controller.py 

controller

Validate password confirmation

Check for unique username

Save LoginVO entry

Save SigninVO entry

Establish ForeignKey relationship

### Login

Defined in controller.py 

controller

Validate username & password

Fetch associated user details

Render welcome page

Return error if invalid credentials

## URL Configuration

Defined in urls.py 

urls

Route	Function
/	Home
/index	Index page
/signin	Signup
/login	Login
/deal	Deal page

## Installation & Setup
### Clone Repository
git clone <repository-url>
cd triptales

### Create Virtual Environment
python -m venv new_env


Activate (Windows):

new_env\Scripts\activate

### Install Dependencies
pip install django pymysql


Add this at the top of settings.py:

import pymysql
pymysql.install_as_MySQLdb()

### Configure MySQL Database

Update settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_database_name',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

### Apply Migrations
python manage.py makemigrations
python manage.py migrate

### Run Development Server
python manage.py runserver


Visit:

http://127.0.0.1:8000/

## Key Files

manage.py – Project entry point 

manage

models.py – Database models 

models

controller.py – Business logic 

controller

urls.py – URL routing 

urls

apps.py – App configuration 

apps

## Known Limitations

Passwords stored in plain text (not secure)

Custom authentication instead of Django’s built-in auth system

No session-based authentication

No password hashing

No role-based access control

## Future Improvements

Implement Django Authentication Framework

Add password hashing & salting

Introduce session management

Add logout functionality

Use Django Forms for validation

Add REST API layer

Implement JWT authentication

Add Docker support

## Learning Outcomes

This project demonstrates:

Django project structure

MySQL database integration

Model relationships with ForeignKey

Form handling & validation

Request-response lifecycle

Basic authentication workflow