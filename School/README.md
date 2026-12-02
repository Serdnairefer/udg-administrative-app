# UDG University Administrative Management System

A desktop administrative application built with **Python (Tkinter)** and **MySQL** to streamline university operations at **Universidad de Guadalajara (UDG)**—covering student enrollment, course scheduling, classroom allocation, and multi-role access control.

## Tech Stack

- **Language:** Python 3
- **GUI Framework:** Tkinter
- **Database:** MySQL (Relational Database Management System)
- **Database Connector:** `mysql-connector-python` _(update if using PyMySQL / SQLAlchemy)_

## Key Features

### 1. Role-Based Access Control (RBAC)

- Authenticates users against a centralized `Users` table and enforces permission boundaries across three distinct institutional roles:
  - **Administrators:** Full CRUD management over academic programs, courses, schedules, buildings/rooms, and user records.
  - **Professors:** View assigned courses, class schedules, room assignments, and enrolled student rosters.
  - **Students:** Browse available course sections, inspect real-time seat availability, and manage term enrollments.

### 2. Course & Schedule Management

- Tracks granular section metadata including assigned professor, academic career/program, days, time slots, building, classroom, and live seat capacity (`available spots`).
- Enforces scheduling consistency across instructors, time blocks, and physical classrooms.

### 3. Relational Database Architecture (11-Table Schema)

Designed around a normalized relational schema utilizing primary and foreign key constraints to maintain referential integrity and resolve many-to-many relationships:

- **Core Entities:** `Users`, `Students`, `Professors`, `Careers`, `Courses`, `Groups`
- **Facility & Time Entities:** `Buildings`, `Rooms`, `Hours`
- **Junction / Associative Tables:**
  - `Students_Groups` (maps many-to-many student enrollments to specific course sections)
  - `Professors_Courses` (maps qualified instructors to catalog courses)

## Screenshots

_(Add 2–3 screenshots inside `docs/screenshots/` and update the paths below)_

|              Role Login              |         Course & Schedule Manager          |                Enrollment View                 |
| :----------------------------------: | :----------------------------------------: | :--------------------------------------------: |
| ![Login](docs/screenshots/login.PNG) | ![Schedule](docs/screenshots/schedule.PNG) | ![Enrollment](docs/screenshots/enrollment.PNG) |

## Getting Started

### Prerequisites

- Python 3.8+
- MySQL Server 8.0+

### Local Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/udg-admin-system.git](https://github.com/your-username/udg-admin-system.git)
   cd udg-admin-system
   ```
