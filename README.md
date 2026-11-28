

# EverydayInfo

![EverydayInfo](https://raw.githubusercontent.com/mrabidullah/everydayinfo/main/static/dog-hero.svg)

**EverydayInfo** is a responsive Django 5.2 publishing platform for practical guides and lifestyle information. The live website is available at [https://everydayinfo.site](https://everydayinfo.site).

It includes a modern editorial homepage, searchable articles, topic categories, rich-text Django administration, SEO metadata, sitemap generation, and support for SQLite or MySQL.

## Live Website

- **Website:** https://everydayinfo.site
- **Search:** https://everydayinfo.site/search/
- **Administration:** https://everydayinfo.site/admin/
- **Sitemap:** https://everydayinfo.site/sitemap.xml
- **Robots:** https://everydayinfo.site/robots.txt

## Features

- Responsive editorial homepage
- Article publishing and management
- Category-based topic hubs
- Article search with pagination
- Rich-text TinyMCE editor
- Author, reviewer, source, and keyword support
- SEO titles and descriptions
- Canonical URLs
- Article noindex support
- Open Graph and Twitter metadata
- Article and breadcrumb JSON-LD
- XML sitemap
- Robots configuration
- SQLite local database
- MySQL production database
- Tailwind CSS and custom CSS
- Legacy article migration
- Configurable homepage settings
- Veterinary and affiliate disclosure pages
- Static pages for contact and information

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Application runtime |
| Django 5.2 | Web framework and admin |
| SQLite | Local development database |
| MySQL 8+ | Production database |
| Tailwind CSS 4 | Utility CSS compilation |
| TinyMCE | Rich-text publishing |
| Pillow | Image processing |
| django-tinymce | TinyMCE integration |
| Bleach | Rich-text sanitization |
| python-slugify | Slug generation |

## Project Structure

```text
everydayinfo/
├── artical/             # Articles, categories, authors, migrations and search
├── category_page/       # Category detail pages
├── confi/               # Django settings, routes, sitemap and WSGI
├── content/             # Bundled content images
├── homepage/            # Homepage media
├── images/              # Shared static images
├── media/               # Uploaded article and social images
├── static/css/          # Tailwind and custom stylesheets
├── templates/           # Website templates
├── tool/                # Static pages and tools
├── .env.example         # Example environment variables
├── manage.py            # Django command entry point
├── package.json         # Tailwind build scripts
└── requirements.txt     # Python dependencies
```

## Requirements

- Python 3.10 or newer
- MySQL 8 or newer for production
- SQLite for local development
- Node.js and npm only for rebuilding CSS
- Git

## Local Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mrabidullah/everydayinfo.git
cd everydayinfo
```

### 2. Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Packages

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Create the Environment File

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux or macOS**

```bash
cp .env.example .env
```

Do not commit the `.env` file.

### 5. Configure Environment Variables

Example local configuration:

```dotenv
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=replace-with-a-random-private-value
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
SITE_URL=http://127.0.0.1:8000
DJANGO_MEDIA_ROOT=
DJANGO_STATIC_ROOT=
DJANGO_SECURE_SSL_REDIRECT=False
DJANGO_HSTS_SECONDS=0

MYSQL_DATABASE=
MYSQL_USER=
MYSQL_PASSWORD=
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
```

## Environment Variables

| Variable | Purpose |
| --- | --- |
| `DJANGO_DEBUG` | Enables Django debug mode |
| `DJANGO_SECRET_KEY` | Cryptographic secret used by Django |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hostnames |
| `SITE_URL` | Canonical public origin without a trailing slash |
| `DJANGO_MEDIA_ROOT` | Optional external media directory |
| `DJANGO_STATIC_ROOT` | Optional collected static directory |
| `MYSQL_DATABASE` | MySQL database name |
| `MYSQL_USER` | MySQL username |
| `MYSQL_PASSWORD` | MySQL password |
| `MYSQL_HOST` | MySQL host |
| `MYSQL_PORT` | MySQL port |
| `DJANGO_SECURE_SSL_REDIRECT` | Enables production HTTPS redirects |
| `DJANGO_HSTS_SECONDS` | HSTS duration in seconds |

## Database Configuration

### SQLite

Leave `MYSQL_DATABASE` empty:

```dotenv
MYSQL_DATABASE=
```

The project will use `db.sqlite3` in the repository directory.

### MySQL

Set `MYSQL_DATABASE` and the MySQL connection variables:

```dotenv
MYSQL_DATABASE=everydayinfo
MYSQL_USER=database_user
MYSQL_PASSWORD=database_password
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
```

Create the database:

```sql
CREATE DATABASE everydayinfo
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

## Initialize the Project

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:

- **Website:** http://127.0.0.1:8000/
- **Admin:** http://127.0.0.1:8000/admin/

## Publishing Articles

1. Open the Django Admin.
2. Sign in with your superuser account.
3. Create or select topic categories.
4. Open **Articles** and select **Add Article**.
5. Enter the title, introduction, excerpt, category, and article body.
6. Upload a featured image.
7. Set the publication status.
8. Complete the SEO fields.
9. Add only genuine author, reviewer, and source information.
10. Save and publish the article.

### Article SEO Fields

Each article supports:

- SEO title
- SEO description
- Canonical URL override
- Noindex setting
- Open Graph title
- Open Graph description
- Social image
- Search intent
- Research keywords
- Legacy import reference

Do not publish fabricated authors, reviewers, statistics, credentials, or medical claims.

## Homepage Configuration

The homepage can be configured in Django Admin.

Available settings include:

- Hero title
- Hero image
- SEO title
- SEO description
- Canonical URL
- Open Graph title
- Open Graph description
- Social image
- Noindex setting

## Search

Search articles using:

```text
/search/?q=search+term
```

For example:

```text
http://127.0.0.1:8000/search/?q=health
```

Search includes:

- Article title
- Introduction
- Excerpt
- Rich-text body
- Category
- Research keywords

Search pages are marked `noindex`.

## Public Routes

| Route | Purpose |
| --- | --- |
| `/` | Homepage |
| `/search/` | Article search |
| `/description/<slug>/` | Published article |
| `/guide/<pk>/` | Legacy guide redirect |
| `/category/<slug>/` | Category article hub |
| `/tool/` | Tools page |
| `/about/` | About page |
| `/trending/` | Trending articles |
| `/ed/` | Editorial page |
| `/pr/` | Privacy page |
| `/sp/` | Support page |
| `/veterinary-disclaimer/` | Veterinary disclaimer |
| `/affiliate-disclosure/` | Affiliate disclosure |
| `/admin/` | Django administration |
| `/sitemap.xml` | XML sitemap |
| `/robots.txt` | Robots policy |
| `/tinymce/` | TinyMCE integration |
| `/media/<filename>` | Uploaded media during development |

## Legacy Content Migration

Legacy content is migrated into the unified `Article` model.

Before production migration:

1. Back up the database.
2. Back up the media directory.
3. Test migrations on staging.
4. Synchronize legacy content.
5. Review all imported copy.
6. Verify images and internal links.
7. Verify publication status.
8. Correct SEO metadata.
9. Quarantine unsuitable content.

Synchronize legacy content:

```bash
python manage.py sync_legacy_content
```

Legacy `/guide/<pk>/` URLs redirect to unified article URLs when matching content is available.

## Tailwind CSS

Install Node dependencies:

```bash
npm install
```

Build the production CSS:

```bash
npm run build:css
```

Run the CSS watcher:

```bash
npm run dev:css
```

CSS files:

- `static/css/tailwind.css`
- `static/css/styles.css`
- `static/css/dog-care.css`
- `static/css/forms.css`
- `static/css/homepage-image.css`

## Tests and Verification

Check the Django configuration:

```bash
python manage.py check
```

Run deployment checks:

```bash
python manage.py check --deploy
```

Check migrations:

```bash
python manage.py makemigrations --check --dry-run
python manage.py migrate
```

Run all tests:

```bash
python manage.py test
```

Run article tests:

```bash
python manage.py test artical
```

## Production Environment

Example:

```dotenv
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=replace-with-a-strong-random-production-secret
DJANGO_ALLOWED_HOSTS=everydayinfo.site,www.everydayinfo.site
SITE_URL=https://everydayinfo.site
DJANGO_MEDIA_ROOT=/var/www/everydayinfo/media
DJANGO_STATIC_ROOT=/var/www/everydayinfo/staticfiles
DJANGO_SECURE_SSL_REDIRECT=True
DJANGO_HSTS_SECONDS=31536000

MYSQL_DATABASE=everydayinfo
MYSQL_USER=database_user
MYSQL_PASSWORD=database_password
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
```

Set `SITE_URL` to the real public HTTPS origin without a trailing slash.

## Production Deployment

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
python manage.py check --deploy
```

### 2. Back Up Data

MySQL backup:

```bash
mysqldump --single-transaction -u database_user -p everydayinfo > backup.sql
```

Media backup:

```bash
tar -czf media-backup.tar.gz /var/www/everydayinfo/media
```

### 3. Run Migrations

```bash
python manage.py migrate
python manage.py sync_legacy_content
```

### 4. Collect Static Files

```bash
python manage.py collectstatic --no-input
```

Configure the web server or object storage to serve:

- `/static/` from `DJANGO_STATIC_ROOT`
- `/media/` from `DJANGO_MEDIA_ROOT`

### 5. Create an Administrator

```bash
python manage.py createsuperuser
```

### 6. Start Django

Gunicorn example:

```bash
gunicorn confi.wsgi:application --bind 127.0.0.1:8000
```

Gunicorn is not included in `requirements.txt`.

### 7. Configure HTTPS

Terminate TLS with a trusted proxy or web server. Make sure Django receives the correct forwarded HTTPS scheme.

Verify:

- Homepage
- Article pages
- Category pages
- Search
- Django Admin
- Uploaded media
- Sitemap
- Robots file
- HTTPS redirects
- Canonical URLs
- Security headers

## Database Backups

### SQLite

Stop application writes before copying:

```bash
cp db.sqlite3 db.sqlite3.backup
```

### MySQL

```bash
mysqldump --single-transaction --routines --triggers \
  -u database_user -p everydayinfo > everydayinfo.sql
```

Back up the media directory separately:

```bash
tar -czf everydayinfo-media.tar.gz /path/to/media
```

## Security Checklist

- Use a unique production secret key.
- Set `DJANGO_DEBUG=False`.
- Restrict `DJANGO_ALLOWED_HOSTS`.
- Use HTTPS.
- Configure proxy headers correctly.
- Use strong administrator passwords.
- Keep dependencies updated.
- Never commit `.env` or database files.
- Never commit credentials.
- Back up database and media before migrations.

## SEO Checklist

- Set `SITE_URL=https://everydayinfo.site`.
- Verify the canonical hostname.
- Verify `/robots.txt`.
- Verify `/sitemap.xml`.
- Submit the sitemap to Google Search Console.
- Review article and category structured data.
- Review Open Graph images.
- Review legacy content before indexing.
- Add genuine author and source information.
- Use unique article titles and descriptions.
- Test mobile layouts.
- Test article and category links.
- Monitor crawl and indexing reports.

## Current Production Notes

- Production content should receive editorial review.
- Imported legacy copy should be reviewed before further indexing.
- The veterinary and affiliate pages describe features that may not yet be connected.
- Real author, reviewer, source, and review details should be provided rather than invented.
- The repository does not currently include a configured newsletter provider or ad network.
- Contact details and data-retention text must match the deployed service.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make focused changes.
4. Run migration checks and tests.
5. Test desktop and mobile layouts.
6. Submit a pull request.

Example:

```bash
git checkout -b feature/improved-layout
python manage.py test
python manage.py makemigrations --check --dry-run
git add .
git commit -m "Improve layout"
git push origin feature/improved-layout
```

## License

No license is currently specified in this repository. Add a license before permitting reuse or redistribution of the source code.
