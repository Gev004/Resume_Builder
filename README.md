# SkillBridge Resume Builder

SkillBridge is a Django web application for creating professional resumes, previewing them with different templates, exporting them as PDF files, and matching resumes against job listings from external job APIs.

## Features

- User registration, login, logout, and password reset
- Resume creation with multiple templates
- Resume sections for summary, skills, education, experience, languages, and certificates
- Resume editing, preview, and deletion
- PDF export using Playwright
- Job matching based on resume content
- External job search integration with Adzuna and Remotive

## Tech Stack

- Python
- Django
- PostgreSQL
- Playwright
- scikit-learn
- Requests
- Pillow

## Project Structure

```text
Diploma_proj/
|-- requirements.txt
|-- README.md
|-- .env
`-- resume_builder/
    |-- manage.py
    |-- resume_builder/
    |   |-- settings.py
    |   |-- urls.py
    |   `-- ...
    |-- resume/
    |   |-- models.py
    |   |-- views.py
    |   |-- templates/
    |   `-- static/
    |-- myauth/
    |   |-- views.py
    |   |-- forms.py
    |   `-- templates/
    `-- job_matcher/
        |-- views.py
        |-- models.py
        `-- services/
```

## Main Apps

### `resume`

Handles the main resume workflow:

- selecting a template
- creating and editing resumes
- previewing resumes
- exporting resumes as PDF
- managing dashboard views

### `myauth`

Handles authentication features:

- registration
- login/logout
- password reset templates and flows

### `job_matcher`

Handles job discovery and scoring:

- building a search query from resume data
- fetching jobs from Adzuna and Remotive
- ranking results with TF-IDF and cosine similarity

## Requirements

Before running the project, make sure you have:

- Python 3.11+ recommended
- PostgreSQL installed and running
- `pip`
- Playwright browser binaries installed

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies.
4. Create a PostgreSQL database.
5. Add environment variables in `.env`.
6. Run migrations.
7. Start the development server.

### Windows PowerShell example

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
cd resume_builder
python manage.py migrate
python manage.py runserver
```

## Environment Variables

Create a `.env` file in the project root and define:

```env
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432

API_ID=your_adzuna_app_id
API_KEY=your_adzuna_app_key

EMAIL_USER=your_email_address
EMAIL_PASSWORD=your_email_app_password
```

## Database Configuration

The project is configured to use PostgreSQL in `resume_builder/settings.py`. Make sure the database in `.env` already exists before running migrations.

## Running the Project

From the `resume_builder` directory:

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open the app at:

```text
http://127.0.0.1:8000/
```

## Resume Workflow

1. Register or log in.
2. Choose a resume template.
3. Fill in personal information and resume sections.
4. Preview the generated resume.
5. Download it as PDF.
6. Run job matching for a saved resume.

## Job Matching

The job matcher:

- extracts key content from a saved resume
- builds a search query from experience and skills
- fetches jobs from Adzuna and Remotive
- scores each job using TF-IDF cosine similarity
- sorts results by best match percentage

## Notes

- PDF export depends on Playwright and Chromium being installed locally.
- Email-based password reset requires valid SMTP credentials.
- Adzuna job search requires valid API credentials.
- Media uploads are stored in `resume_builder/media/`.
- The repository currently includes local development artifacts such as `db.sqlite3`, uploaded media, and `__pycache__` files.

## Future Improvements

- Add automated tests for resume creation and job matching
- Add Docker support
- Add production settings and secret management
- Improve job filtering by country, role, and seniority
- Add resume sharing or public links

## License

This project is for educational or diploma-project use unless you define a separate license.
