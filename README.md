# Ders Yönetim Sistemi - Backend

Django ve Django Rest Framework ile yazılmış örnek bir ders yönetim API'si. Öğretmen, öğrenci ve ders kayıtlarını tutar; e-posta ile kullanıcı kaydı ve JWT ile giriş içerir.

[English version below](#course-management-system---backend)

## Özellikler

- E-posta ile kayıt, giriş ve şifre değiştirme (özel kullanıcı modeli)
- Öğretmen, ders ve öğrenci kayıtlarını ekleme, listeleme, güncelleme ve silme
- Öğrenciyi birden fazla derse kaydetme ve sınıf öğretmeni atama
- Ana sayfada Swagger ile denenebilir API dokümantasyonu
- Django yönetim paneli

## Teknolojiler

Python, Django 5.1, Django Rest Framework, Simple JWT, drf-spectacular, PostgreSQL

## Kurulum

1. Depoyu klonlayın:

```bash
git clone https://github.com/OmerGokdemir/Course_Management_System_Backend.git
cd Course_Management_System_Backend
```

2. Paketleri yükleyin:

```bash
pip install -r requirements.txt
```

3. PostgreSQL'de `course_management_system` adında bir veritabanı oluşturun. `.env.example` dosyasını `.env` adıyla kopyalayıp veritabanı bilgilerinizi yazın. `SECRET_KEY` için şu komutun çıktısını tek tırnak içinde kullanın:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

4. Tabloları oluşturup sunucuyu başlatın:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API dokümantasyonu: http://127.0.0.1:8000/

## API adresleri

| Adres | İşlev |
|---|---|
| `/api-user/register/` | Kullanıcı kaydı |
| `/api-user/login/` | Giriş, JWT alma |
| `/api-user/change-password/` | Şifre değiştirme (giriş gerekir) |
| `/api-user/users/` | Kullanıcı işlemleri (yalnızca yönetici) |
| `/api/teachers/` | Öğretmen işlemleri |
| `/api/courses/` | Ders işlemleri |
| `/api/students/` | Öğrenci işlemleri |
| `/api/token/`, `/api/token/refresh/` | Token alma ve yenileme |

Giriş gerektiren isteklerde token şu başlıkla gönderilir: `Authorization: Bearer <access_token>`

## Yetkiler

- **Girişsiz:** yalnızca kayıt, giriş ve API dokümantasyonu
- **Kullanıcı:** öğretmenleri ve dersleri görür, öğrenci kayıtlarından yalnızca kendisininkini görür
- **Yönetici (`is_staff`):** tüm kayıtları ekler, günceller ve siler

## Testler

```bash
python manage.py test
```

## Klasör yapısı

- `core/`: proje ayarları ve ana URL'ler
- `users/`: kullanıcı modeli, kayıt ve giriş
- `students/`: öğretmen, ders ve öğrenci modülleri
- `schema.yml`: OpenAPI şeması

## Lisans

MIT

---

# Course Management System - Backend

A sample course management API built with Django and Django Rest Framework. It stores teachers, students and courses, with email registration and JWT login.

## Features

- Email registration, login and password change (custom user model)
- Create, list, update and delete teachers, courses and students
- Enroll a student in several courses and assign a class teacher
- Interactive Swagger documentation on the home page
- Django admin panel

## Tech stack

Python, Django 5.1, Django Rest Framework, Simple JWT, drf-spectacular, PostgreSQL

## Setup

```bash
git clone https://github.com/OmerGokdemir/Course_Management_System_Backend.git
cd Course_Management_System_Backend
pip install -r requirements.txt
```

Create a PostgreSQL database named `course_management_system`. Copy `.env.example` to `.env`, fill in your database details and set `SECRET_KEY` (in single quotes) to the output of:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Then run:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API documentation: http://127.0.0.1:8000/. The endpoints are listed in the table above.

## Permissions

- **Anonymous:** registration, login and API documentation only
- **User:** can read teachers and courses, and only their own student record
- **Staff (`is_staff`):** can create, update and delete all records

Run the tests with `python manage.py test`.

## License

MIT
