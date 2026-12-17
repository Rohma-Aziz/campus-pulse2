# CampusPulse

A web platform where students give structured feedback about campus facilities and faculty, and the administration gets dashboards and analytics to act on it. It also includes a community feed with moderation, so students can talk openly while admins keep it safe.

Built with Flask, SQLAlchemy and PostgreSQL.

## Features

### For students
- Sign up and log in (students only; admin accounts are created separately)
- Submit structured feedback: category, title, description and a 1 to 5 rating
- Submit anonymously if preferred (department is filled in from the profile)
- Track submissions with status (Pending, In Progress, Resolved) and admin replies
- Fill in faculty feedback forms published for their department and semester (rate every question 1 to 5, add optional comments; fully anonymous)
- Community feed: post, like, comment and report

### For admins
- View and filter all feedback, update status and reply to students
- Analytics dashboard: satisfaction by department and category, with key insights
- **Faculty feedback forms:**
  - Generate a form per department, semester and session, with faculty/subject rows and rating questions (default questions plus custom ones)
  - **Preview a form before publishing it to students** (see below)
  - Publish, close and re-publish forms, delete forms
  - Per-form analytics (averages per faculty and question, response rate, insights) and CSV export
- Moderation queue for reported posts (approve or remove)
- Official replies and admin-only categories (such as Notices) on the community feed

### Safety and quality
- Hashed passwords, CSRF protection on every form, HTTP-only session cookies
- Role-based access control (student and admin, with department-scoped admins)
- Profanity filter on posts, comments and faculty comments
- Posts are auto-hidden after repeated reports
- Server-side validation of all inputs

## Previewing a faculty form before publishing

New faculty feedback forms are created as **drafts**, hidden from students. After generating a form you are taken to the preview page, which shows exactly what students of that department and semester will see.

- Open it any time from **Faculty Feedback Forms** with the **Preview** button.
- You can click ratings to try the form out, but nothing is saved. The submit button is disabled in preview.
- Use **Publish to students** on the preview page (or on the list) when you are happy. Use **Close form** to take a published form down.
- To change a draft, delete it and generate it again.

## Tech stack

| Layer | Tools |
|---|---|
| Backend | Python, Flask, Flask-SQLAlchemy / SQLAlchemy, Flask-WTF (CSRF) |
| Database | PostgreSQL (via `psycopg2-binary`) |
| Analytics | pandas |
| Moderation | better_profanity |
| Config | python-dotenv |
| Production server | gunicorn |
| Frontend | Jinja2 templates, Tailwind CSS, Font Awesome |

## Project structure

```
campus-pulse2/
├── app/
│   ├── __init__.py            # app factory, config, blueprints, create-admin command
│   ├── models.py              # User, Post, Comment, Like, Report, Feedback, faculty feedback models
│   ├── auth.py                # signup, login, logout
│   ├── feedback.py            # student feedback: submit, my submissions, manage
│   ├── feed.py                # community feed
│   ├── admin.py               # moderation queue
│   ├── faculty_feedback.py    # faculty feedback forms (admin + student), preview, analytics, CSV
│   ├── analytics.py           # analytics helpers (pandas)
│   ├── routes/
│   │   └── analytics_routes.py
│   ├── utils.py               # login_required, admin_required, profanity checks
│   └── templates/             # Jinja2 templates (ff_*.html for faculty feedback)
├── run.py                     # entry point
├── requirements.txt
└── README.md
```

## Getting started

### Prerequisites
- Python 3.10 or later
- A PostgreSQL database (local, or a hosted one such as Neon, Supabase or Render)

### 1. Clone and install

```bash
git clone <your-repo-url>
cd campus-pulse2

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=replace-with-a-long-random-string
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DBNAME
```

| Variable | Description |
|---|---|
| `SECRET_KEY` | Signs session cookies and CSRF tokens. Always set your own value in production. |
| `DATABASE_URL` | SQLAlchemy connection string for your PostgreSQL database. |

Never commit `.env` to Git.

### 3. Create the tables

Tables are created automatically the first time the app starts (`db.create_all()`), so no separate migration step is needed.

### 4. Create an admin account

Students sign up through the app. Admins are created from the command line:

```bash
flask --app run create-admin admin@example.com "Admin Name"
```

You will be asked for a password. An admin with the default `Admin` department can see all departments. Create department admins by giving them a real department (for example CSE) so they only manage that department's forms.

### 5. Run the app

```bash
python run.py
```

Open http://localhost:5000.

For production, use gunicorn:

```bash
gunicorn run:app
```

## Usage guide

**Student**
1. Sign up with your department, year and semester, then log in.
2. Use **Submit Feedback** for facility issues, or the **Community Feed** to post and comment.
3. Open published faculty forms from the Submit Feedback page, rate each faculty and submit. Each form can be submitted once.
4. Check **My Submissions** for status updates and admin replies.

**Admin**
1. Log in and open **Faculty Feedback Forms** to generate a form.
2. Review it in the preview, then publish it.
3. Watch responses in **Analytics**, export to CSV, and close the form when the window ends.
4. Use **Manage Issues** and the **Moderation Queue** to handle student feedback and reported posts.

## Main routes

| Route | Who | Purpose |
|---|---|---|
| `/signup`, `/login` | Everyone | Authentication |
| `/feed/` | Logged in | Community feed |
| `/feedback/new` | Student | Submit feedback and see open faculty forms |
| `/feedback/mine` | Student | My submissions |
| `/feedback/manage` | Admin | Manage and reply to feedback |
| `/analytics` | Admin | Feedback analytics |
| `/admin/moderation` | Admin | Moderation queue |
| `/faculty-feedback/admin` | Admin | List, publish, close and delete faculty forms |
| `/faculty-feedback/admin/new` | Admin | Generate a form |
| `/faculty-feedback/admin/<id>/preview` | Admin | Preview a form before publishing |
| `/faculty-feedback/admin/<id>/analytics` | Admin | Per-form analytics |
| `/faculty-feedback/admin/<id>/export.csv` | Admin | CSV export |
| `/faculty-feedback/form/<id>` | Student | Fill a published form |

## Contributing

1. Fork the repository and create a branch: `git checkout -b feature/your-feature`
2. Make your changes and test them locally
3. Open a pull request describing what changed and why

## License

Add a license of your choice (for example MIT) before publishing this repository.