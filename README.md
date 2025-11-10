
# Elysiancasts - Simple Django + Tailwind CDN E‑commerce Starter

Contents in this zip create a minimal Django project (skeleton) and a `store` app with:
- Product listing and detail
- Session-based cart (add/remove)
- Checkout form to submit an order (stored in the DB)
- Tailwind CDN usage (no build step)
- Font Awesome icons
- Responsive, simple, elegant UI with white / black / green theme
- Included logo (Logo-1.png)

## Quick start

1. Create virtualenv and install Django:
```bash
python -m venv venv
source venv/bin/activate    # or `venv\Scripts\activate` on Windows
pip install django==4.2
```

2. Unzip (already unzipped) and run migrations:
```bash
python manage.py migrate
python manage.py createsuperuser  # optional, to access admin
python manage.py runserver
```

3. Visit http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/  (register products via admin)

Notes:
- Media/static: static files are in the `static/` folder. The logo is included.
- This is a starter project; expand as needed.
