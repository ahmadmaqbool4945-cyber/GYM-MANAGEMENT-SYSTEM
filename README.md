# Gym Management System

A Python-based Gym Management System built with Object-Oriented Programming, JSON file handling, and Streamlit. It helps gym administrators manage members, memberships, payments, trainers, and attendance through the dashboard. The project demonstrates classes, inheritance, encapsulation, data persistence, and collaborative development using GitHub.

## Project Overview

The Gym Management System is a student project designed to organize common gym
administration tasks. It is being developed using Python, Object-Oriented
Programming (OOP), JSON file handling, and Streamlit.

## Planned Features

- **Dashboard:** Show an overview of gym activity.
- **Member Management:** Register, view, search, update, and delete members.
- **Membership Management:** Create membership plans and track start and expiry dates.
- **Payment Management:** Record payments and calculate revenue.
- **Trainer Management:** Store and view trainer information.
- **Attendance Management:** Record member check-ins and view attendance history.

## Technologies

- Python
- Streamlit
- JSON
- Git and GitHub

## Project Structure

The project is being organized into separate modules so team members can work
on different features and integrate them through the development branch.

```text
GYM-MANAGEMENT-SYSTEM/
├── app.py
├── member_management.py
├── membership_payment.py
├── trainer_attendance.py
├── data/
├── requirements.txt
└── README.md
```

The exact structure may change as development progresses.

## Setup

1. Install Python.
2. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   cd GYM-MANAGEMENT-SYSTEM
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

## Data Storage

The project uses JSON files for local data persistence. The application creates
or updates data files when records are saved. Do not commit real personal or
payment information to a public repository.

## Team Workflow

- `main`: stable project version.
- `development`: shared integration and testing branch.
- Individual branches: each team member develops their assigned features.
- Pull requests: team members submit changes for review before merging into
  `development`.

## Project Status

This is a work in progress. Features should be tested and integrated before
being described as complete.

## Academic Purpose

This project is developed for learning and demonstrating OOP, file handling,
Streamlit application development, and collaborative GitHub workflows.
