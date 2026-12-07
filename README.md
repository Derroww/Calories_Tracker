# Calorie Counter

A Django web app for tracking the calories you eat each day. Users create an account, log foods with their calorie counts, and see a running daily total. Staff users get a dashboard showing every user's totals for today.

**Live site:** https://mathekasarah-prog.github.io/Calories_Tracker/

> Built as a learning project. It is not intended for production use.

## Features

- Add food items with a name and calorie count
- View all of today's foods
- Edit or remove a food item
- Automatic total of today's calories
- Reset the day (clears today's items)
- User registration, login and logout
- Each user sees only their own food items
- Staff dashboard showing all users' items and calories for today
- Django admin site for managing users and food items
- Responsive layout styled with Tailwind CSS

## Tech stack

| Area | Technology |
|------|------------|
| Language | Python 3.x |
| Framework | Django 3.2 |
| Database | PostgreSQL |
| Styling | HTML5, CSS3, Tailwind CSS |
| Static files | WhiteNoise |
| Server | Gunicorn |
| Hosting | Render |
| Version control | Git and GitHub |

## Project structure

```
config/             Project settings and root URLs
calorie_tracker/    Food items: model, forms, views, templates, admin
accounts/           Registration, login, logout, staff dashboard
assets/input.css    Tailwind source file
requirements.txt    Python dependencies
.env.example        Template for environment variables
```

## Local setup

These steps use Git Bash on Windows. Adjust the activate path on macOS or Linux (`source venv/bin/activate`).

1. **Clone the repository**
   ```bash
   git clone https://github.com/mathekasarah-prog/Calories_Tracker.git
   cd Calories_Tracker
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/Scripts/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a PostgreSQL database.** In `psql` or pgAdmin:
   ```sql
   CREATE DATABASE calories_db;
   ```

5. **Set environment variables.** Copy `.env.example` to `.env` and fill in your own values:
   ```
   SECRET_KEY=a-long-random-string
   DEBUG=True
   DATABASE_URL=postgresql://sarahm:YQZPGGv9sxLGrtUg2HNDLGtUbH75By36@dpg-dcb1n8ou01pc73es5he0-a/calories_db_caih
   ```
   Never commit `.env`. If your password contains special characters such as `@` or `#`, URL-encode them.

6. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create an admin account.** The username you choose appears at the top of the page when you log in.
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the server**
   ```bash
   python manage.py runserver
   ```
   Open http://127.0.0.1:8000 and log in at `/accounts/login/`.

### Rebuilding the Tailwind CSS

Only needed if you change the HTML classes:

```bash
npm install
npx @tailwindcss/cli -i assets/input.css -o calorie_tracker/static/calorie_tracker/output.css --minify
```

## Usage

1. **Register** a new account, or log in with an existing one.
2. Enter a food name and its calories, then click **Add food**.
3. Use **Edit** or **Remove** next to any item.
4. The green box shows the total calories for today.
5. Click **Reset day** to clear all of today's items (you will be asked to confirm).

### Staff and admin users

- **Dashboard** (`/accounts/dashboard/`): shows each user's item count and calories for today. Only staff can open it; others get a 403 page.
- **Admin site** (`/admin/`): create, edit and delete users and food items.
- To make an existing user staff, log in to `/admin/`, open **Users**, select the user, tick **Staff status** and save.
- Grant staff status only to people you trust. Avoid giving superuser status on a live site.

## Running your own copy (forks)

Admin accounts are stored in each database, not in Git, so a fork starts with no users. Follow the local setup above and create your own superuser in step 7. Your own username will then show in the navigation bar.

## Deployment on Render

1. Push the project to GitHub.
2. In Render, create a **PostgreSQL** database. Copy its **Internal Database URL**.
3. Create a **Web Service** from your GitHub repository, in the same region as the database.
4. Set the commands:
   - **Build command:**
     ```
     pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate
     ```
   - **Start command:**
     ```
     gunicorn config.wsgi:application
     ```
5. Add environment variables:

   | Key | Value |
   |-----|-------|
   | `SECRET_KEY` | a new, long random string |
   | `DEBUG` | `False` |
   | `DATABASE_URL` | the Internal Database URL |
   | `PYTHON_VERSION` | optional, e.g. `3.10.13` (or add a `.python-version` file) |

6. Make sure `ALLOWED_HOSTS` includes `.onrender.com` and `CSRF_TRUSTED_ORIGINS` includes your live URL in `config/settings.py`.
7. Deploy, then create an admin account for the live site (Render Shell, or run `createsuperuser` locally with the production `DATABASE_URL`).
8. Replace the live link at the top of this file with your real URL.

Note: free Render PostgreSQL databases expire after 30 days, and free web services sleep after a period of inactivity, so the first request may be slow.

## Security

- Secrets are read from environment variables, never committed
- CSRF protection on all forms; deletion and reset accept POST only
- Users can access only their own items (queries filter by the logged-in user)
- Password validation and hashing through Django's auth system
- HTTPS-only cookies and redirects when `DEBUG=False`

## Screenshots

<img width="640" height="764" alt="image" src="https://github.com/user-attachments/assets/cdbfbe11-b0b6-4b1d-9139-51e3b49c9262" />


```
<img width="640" height="764" alt="image" src="https://github.com/user-attachments/assets/37d4fe8b-df47-40f0-a6d9-a392c08ff7f8" />

```

## Author

NAME: https://github.com/mathekasarah-prog!
