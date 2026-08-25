# Campus Lost & Found

## About

Campus Lost & Found is a small web application I built to make it easier for students to report things they have lost or found on campus.

The idea is simple: a student can submit the details of an item, and other students can view and search through the reported items.

## Features

- Report a lost item
- Report a found item
- View recently reported items
- Search for items by name, category, description, or location
- See whether an item is Lost, Found, or Returned
- Mark an item as returned

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2

## How It Works

The application uses Flask as the backend. When a user submits a lost or found item, the information is sent to Flask and stored in an SQLite database.

The homepage retrieves the stored items from the database and displays them using Jinja templates.

Users can also search through the reported items and update an item's status when it has been returned.

## Project Structure

```text
CampusLostFound/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    ├── report_lost.html
    └── report_found.html

## How to Run

1. Create and activate a Python virtual environment.
2. Install the required packages using:

   pip install -r requirements.txt

3. Run the Flask application:

   python app.py

4. Open the local Flask URL shown in the terminal.

##What I Learned

While building this project, I learned how the different parts of a web application work together. I worked with Flask routes and HTML forms, connected the application to an SQLite database, used Jinja to display database records dynamically, and added features such as searching and updating item status.

##Future Improvements

Some features I would like to add in the future are:

-User login and authentication
-Image uploads for lost and found items
-Better matching between lost and found reports
-Notifications when a possible match is found
-Cloud deployment