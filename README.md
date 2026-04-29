# 🎓 EduRecruit — Kochi EdTech Student Recruitment Dashboard

A Django-based student recruitment management dashboard built for the Kochi EdTech team assignment.

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install django

# 2. Run migrations
python manage.py makemigrations students
python manage.py migrate

# 3. Create superuser (for /admin panel)
python manage.py createsuperuser

# 4. Start the server
python manage.py runserver
```

Then open: **http://127.0.0.1:8000/**

---

## 📋 Features

- ✅ Add new student leads (name, email, course interest, status)
- ✅ List all students in a clean table
- ✅ Search by name or email
- ✅ Filter by course interest
- ✅ Stats cards (total, enrolled, new leads)
- ✅ Delete students with confirmation
- ✅ Django Admin panel at `/admin/`
- ✅ Bootstrap 5 responsive UI

## 🗃️ Student Model Fields

| Field | Type | Notes |
|-------|------|-------|
| name | CharField | Full name |
| email | EmailField | Unique |
| course_interest | CharField | Choices: Web Dev, Data Science, AI/ML, etc. |
| status | CharField | new / contacted / enrolled / dropped |
| created_at | DateTimeField | Auto set |

---

## 🤖 AI Tools & Prompts Used

**Tool:** Claude (claude.ai)

**Prompts used:**
1. *"Generate a Django models.py for a Student model with fields: name, email, course_interest (choices), status (choices), created_at"*
2. *"Write Django views for list view with search/filter, add student form, and delete with confirmation"*
3. *"Create Bootstrap 5 templates for a student recruitment dashboard with stat cards, filter form, and table"*
4. *"Write Django forms.py with Bootstrap widget classes for StudentForm"*

**Manual changes made:**
- Adjusted Bootstrap badge colors for status fields
- Added stat cards (total, enrolled, new leads) to list view
- Tuned filter logic to combine search + course filter correctly

---

## ⚠️ Challenges

- Combining `name__icontains` OR filter with course filter required careful queryset chaining
- Bootstrap message tags needed manual mapping in settings.py

---

## 📁 Project Structure

```
recruit_dashboard/
├── manage.py
├── README.md
├── recruit_dashboard/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── students/
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    ├── admin.py
    └── templates/students/
        ├── base.html
        ├── student_list.html
        ├── add_student.html
        └── confirm_delete.html
```
