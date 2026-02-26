# Portfolio Website (Django)

Professional single-page portfolio with:
- Project showcase
- Skills section
- Contact form with email sending

## Run
1. `pip install -r requirements.txt`
2. (Optional) set environment variables from `.env.example`
3. `python manage.py migrate`
4. `python manage.py runserver`

## Email setup
- For real email delivery, use SMTP settings from `.env.example`.
- If SMTP vars are missing, set:
  - `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`
  to print emails in terminal for development.
