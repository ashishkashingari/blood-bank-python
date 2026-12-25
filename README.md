# 🩸 Blood Bank Management System

A simple, responsive web application to register blood donors and find them by blood group or city.

> This is an educational project. It is not a real blood bank or emergency service.

## Features

- Home page with donor counts and blood group shortcuts
- Register a new donor
- Search donors by blood group and city
- Change a donor's availability
- Delete a donor record
- Responsive design for different screen sizes

## Tech Stack

| Part | Technology |
|---|---|
| Frontend | HTML, CSS |
| Backend | Python, Flask |
| Database | MySQL |

## Project Structure

```
blood-bank-python/
├── templates/          # HTML pages
├── static/style.css    # Styles
├── app.py              # All Python code
├── database.sql        # Database and table
└── requirements.txt
```

## Getting Started

### Requirements

- Python 3
- MySQL Server

### Setup

1. Download or clone this repository.
2. Run `database.sql` in MySQL Workbench.
3. In `app.py`, replace `YOUR_PASSWORD` with your MySQL password.
4. Open a terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
python app.py
```

5. Open http://localhost:3000 in your browser.

An internet connection is needed to install Python, MySQL and the packages. After that, the app runs offline.

## Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Home page |
| GET, POST | `/register` | Register a donor |
| GET | `/donors` | List and search donors |
| POST | `/status/<id>` | Change availability |
| POST | `/delete/<id>` | Delete a donor |

## Limitations

- No login or authentication
- Donor availability is not verified automatically
- Runs only on the local computer

## Future Improvements

- Login with user roles
- Verification of donor availability
- Online hosting
