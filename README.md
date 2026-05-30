# Medicheckassistant
# Health Prediction Application

## Project Overview

The Health Prediction Application is a web-based application developed using Python Flask, SQLite, HTML, and Bootstrap.

The application allows users to enter patient information, store health records, perform CRUD operations, validate user inputs, and generate health-related remarks based on blood test values.

## Features

### Create Record

Users can add new patient records by entering:

* Patient Name
* Date of Birth
* Email Address
* Glucose Level
* Hemoglobin Level
* Cholesterol Level

### Read Records

Users can view all stored patient records in a tabular format.

### Update Records

Existing patient information can be modified using the Edit functionality.

### Delete Records

Patient records can be removed from the database.

### Input Validation

The application validates:

* Email format
* Date of Birth (future dates are not allowed)
* Blood test values must be greater than zero

### Health Prediction Logic

The application generates health remarks based on blood test values:

* High glucose level → Possible diabetes risk
* Low hemoglobin level → Possible anemia risk
* High cholesterol level → Cholesterol-related health risk
* Normal values → Health values are normal

### API Integration

The application demonstrates external API integration using Python requests library to fetch external data and display it within the application workflow.

## Technologies Used

### Frontend

* HTML
* Bootstrap 5

### Backend

* Python
* Flask

### Database

* SQLite

### Additional Libraries

* Requests
* Datetime
* Regular Expressions (re)

## Database Structure

The application stores data in a SQLite database table named `records`.

Fields:

* id
* patient_name
* dob
* email
* glucose
* hemoglobin
* cholesterol
* remarks

## Project Structure

HealthPredictionApplication/

* app.py
* README.md
* requirements.txt

## Installation

### Clone or Download the Project

Download the source code or clone the repository.

### Install Dependencies

pip install flask

pip install requests

### Run the Application

py app.py

### Open in Browser

http://127.0.0.1:5000

## Challenges Faced

During development, the following challenges were encountered:

* Implementing CRUD operations
* Managing SQLite database schema changes
* Adding input validation
* Integrating external API functionality
* Connecting frontend and backend components

## Author

Shravya
