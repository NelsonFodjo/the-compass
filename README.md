# 🧭 The Compass
### ALCHE Peer Guidance Platform

> *Navigators give direction. Pathfinders find their way.*

---

## What is The Compass?

The Compass is a command-line Python application that connects ALCHE students through course-based peer matching. Senior students — called **Navigators** — list the courses they have completed and are willing to guide others in. Junior students — called **Pathfinders** — search for a Navigator in the specific course they need help with.

A student can be both a Navigator and a Pathfinder at the same time. A Year 2 student can be guided by a Year 3 in one subject while guiding a Year 1 in another.

The platform is built specifically for ALCHE's structure — four degree programmes, two intakes per year (February and October), across multiple cohorts. Seniority is determined by degree, intake month, and intake year — not just year of study.

---

## The Problem it Solves

At ALCHE, students who need help in a course have no structured way to find senior students who can guide them. Knowledge that exists within the student community goes to waste. The Compass fixes this by making peer guidance searchable, structured, and logged.

---

## Features

- **Register** as a Navigator, Pathfinder, or both
- **Login** with your ALCHE email
- **Navigator setup** — add the courses you can guide and set your capacity (1–5 Pathfinders)
- **Search for a Navigator** — type a course name and see all available Navigators
- **Match logging** — every connection is saved to the database with a timestamp
- **View my matches** — see who you are currently guiding or being guided by
- **No match handling** — if no Navigator is available, a clear message is shown

---

## Degree Programmes Supported

| Degree | Duration |
|---|---|
| BSc Software Engineering | 3 years |
| BSc Computer Science | 4 years |
| BSc Entrepreneurial Leadership | 3 years |
| BSc International Business & Trade | 4 years |

Intakes: **February** and **October** each year.

Year: Validation from **2024** to **2030**

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Database | SQLite via Python's built-in `sqlite3` module |
| Interface | Command-line (terminal) |
| Version Control | Git and GitHub |

No external libraries required. Everything runs with a standard Python 3 installation.

---

## How to Install and Run

### 1. Make sure Python is installed

Open your terminal and type:
```
python --version
```
If you see something like `Python 3.x.x` you are good. If not, download Python from [python.org](https://www.python.org/downloads/).

### 2. Clone this repository

```
git clone https://github.com/your-group/the-compass.git
cd the-compass
```

### 3. Run the app

```
python main.py
```

The database file `compass.db` will be created automatically on the first run. You do not need to set anything up manually.

---

## Project Structure

```
the-compass/
├── main.py              — entry point, runs the app
├── database.py          — database connection and table creation
├── auth.py              — register and login
├── navigator.py         — Navigator-specific functions
├── pathfinder.py        — Pathfinder-specific functions
├── models.py            — Student and Match classes (OOP)
├── utils.py             — shared helper functions
├── compass.db           — SQLite database (auto-created on first run)
├── README.md            — this file
├── CONTRIBUTING.md      — how to contribute, branch rules, PR flow
├── CODE_OF_CONDUCT.md   — team behavior standards (Contributor Covenant v3.0)
└── requirements.txt     — dependencies (none beyond Python stdlib)
```

---

## Database Structure

The app uses three tables stored in `compass.db`:

**students**
Stores every registered user — name, email, degree, intake month, intake year, gender, role, and capacity.

**navigator_courses**
Links each Navigator to the courses they can guide. One row per course per Navigator.

**matches**
Records every Pathfinder-to-Navigator connection — both student IDs, the course name, a timestamp, and status.

---

## How the Matching Works

1. A Pathfinder types the name of the course they need help with
2. The system searches for Navigators who have listed that course AND still have available capacity
3. Results are displayed with name, email, degree, and cohort
4. The Pathfinder selects a Navigator
5. The match is saved to the database
6. The Navigator's contact details are shown on screen

If no Navigators are available, a clear message is shown and the Pathfinder is returned to the main menu.

---

## Team

| Name | Role | Branch |
|---|---|---|
| Nelson Fodjo | Repo Manager — `main.py`, `README.md` | `feature/main-and-readme` |
| Leatitia Mizero | `database.py`, `utils.py` | `feature/database-and-utils` |
| Edith Amondi | `models.py`, `auth.py` | `feature/models-and-auth` |
| Patience Conscience | `navigator.py` | `feature/navigator` |
| Bright-Angel Kalungi | `pathfinder.py` | `feature/pathfinder` |

---

## GCGO Alignment

**Primary:** Education — improving access to peer knowledge at ALCHE  
**Secondary:** Job Creation — Navigators with internship experience can guide Pathfinders preparing for their own internship terms

---

## Submission Info

- **Course:** Introduction to Programming and Databases
- **Project:** Peer Learning Project II (PLP-2)
- **Institution:** African Leadership College of Higher Education (ALCHE)
- **Faculty GitHub:** agbartolome


## Contributions

**Leatitia  Mizero** ([@Mizeroo](https://github.com/Mizeroo)): worked on `database.py` and `utils.py`.

Some of her commits show as "unknown" because Git wasn't configured correctly when they were made, for example commit 11cb83a.
