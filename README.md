# EverydayInfo

<p align="center">
  <strong>Practical guides, useful tips, and everyday information.</strong><br>
  <a href="https://everydayinfo.site/">Live Website</a> ·
  <a href="https://github.com/mrabidullah/everydayinfo">GitHub Repository</a>
</p>

<img width="1917" height="928" alt="image" src="https://github.com/user-attachments/assets/c58fc62b-daa9-4ac5-ac37-b507dfd5eafb" />


**EverydayInfo** is a Django-based publishing website for practical guides and everyday information. The live website is available at **https://everydayinfo.site/**.

The project includes an editorial homepage, searchable articles, topic categories, Django administration, SEO metadata, sitemap generation, and support for SQLite or MySQL.

> **Important — screenshots must be committed:** This README contains image references, not the image files themselves. > Create the `docs/images/` folder, put the 10 actual PNG screenshots in it using the exact filenames listed below, > then commit and push both the README and the image files. A README-only commit cannot display screenshots that are missing from the repository.

## Live Website

| Resource | URL |
| --- | --- |
| Live website | https://everydayinfo.site/ |
| Search | https://everydayinfo.site/search/ |
| Django administration | https://everydayinfo.site/admin/ |
| Sitemap | https://everydayinfo.site/sitemap.xml |
| Robots | https://everydayinfo.site/robots.txt |
| GitHub repository | https://github.com/mrabidullah/everydayinfo |

## Website Screenshots

These ten screenshot positions cover the main public-facing areas of the website. Capture the pages from your live site and save each image in `./docs/images/` with the matching filename.

### 1. Homepage

<img width="1917" height="928" alt="image" src="https://github.com/user-attachments/assets/22c54535-9749-4721-aa49-93d432fb2195" />


### 2. Homepage — featured guides and knowledge hubs

![Featured guides and knowledge hubs](./docs/images/02-featured-guides.png)

### 3. Homepage — tools and useful resources

![Tools and useful resources](./docs/images/03-tools-section.png)

### 4. Article detail page

![Article detail page](./docs/images/04-article-detail.png)

### 5. Article content and reading layout

![Article content layout](./docs/images/05-article-content.png)

### 6. Category or topic page

![Category and topic page](./docs/images/06-category-page.png)

### 7. Search results

![Search results page](./docs/images/07-search-results.png)

### 8. Tools page

![EverydayInfo tools page](./docs/images/08-tools-page.png)

### 9. About page

![About EverydayInfo page](./docs/images/09-about-page.png)

### 10. Django administration

![Django administration dashboard](./docs/images/10-django-admin.png)

## Features

- Responsive editorial homepage
- Published article library
- Category-based topic hubs
- Article search and pagination
- TinyMCE rich-text article publishing
- Article authors and reviewers
- Research sources and keywords
- SEO titles and descriptions
- Canonical URL and `noindex` support
- Open Graph and Twitter metadata
- Article and breadcrumb JSON-LD
- XML sitemap and robots configuration
- SQLite local database support
- MySQL production database support
- Tailwind CSS and custom stylesheets
- Legacy article migration and URL compatibility
- Public and private media support
- Static information pages, including contact and policy pages
- Configurable homepage title and image

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Application runtime |
| Django 5.2 | Web framework, ORM, administration, and routing |
| SQLite | Local development database |
| MySQL 8+ | Production database option |
| Tailwind CSS 4 | Utility CSS compilation |
| TinyMCE | Rich-text article editor |
| Pillow | Image processing |
| django-tinymce | TinyMCE integration |
| Bleach | HTML sanitization |
| python-slugify | Slug generation |

## Project Structure

```text
everydayinfo/
├── artical/             # Articles, categories, authors, migrations, search and admin
├── category_page/       # Category detail pages
├── confi/               # Django settings, URLs, sitemap and WSGI
├── content/             # Bundled static content images
├── homepage/            # Homepage media
├── images/              # Shared static images
├── media/               # Uploaded article and social images
├── static/css/          # Tailwind and custom stylesheets
├── templates/           # Homepage, article and static page templates
├── tool/                # Tools and informational pages
├── docs/
│   └── images/          # README screenshots
├── .env.example         # Example environment configuration
├── manage.py            # Django management entry point
├── package.json         # Tailwind build scripts
└── requirements.txt     # Python dependencies
```

## Requirements

- Python 3.10 or newer
- Git
- SQLite for local development, or MySQL 8+ if configured
- Node.js and npm only if you need to rebuild Tailwind CSS

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/mrabidullah/everydayinfo.git
cd everydayinfo
```

### 2. Create and activate a virtual environment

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

### 3. Install Python dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows, installing MySQL support may require Microsoft C++ Build Tools.

### 4. Create the environment file

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux or macOS**

```bash
cp .env.example .env
```

Never commit your real `.env` file or production credentials.

### 5. Configure environment variables

The following are example development values. Check `.env.example` and the Django settings in this repository before changing deployment configuration.

```dotenv
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=replace-with-a-long-random-development-secret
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

| Variable | Purpose |
| --- | --- |
| `DJANGO_DEBUG` | Enables or disables Django debug mode |
| `DJANGO_SECRET_KEY` | Django cryptographic secret |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hostnames |
| `SITE_URL` | Canonical site origin without a trailing slash |
| `DJANGO_MEDIA_ROOT` | Optional external media directory |
| `DJANGO_STATIC_ROOT` | Optional collected static directory |
| `MYSQL_DATABASE` | MySQL database name; empty uses SQLite where configured |
| `MYSQL_USER` | MySQL username |
| `MYSQL_PASSWORD` | MySQL password |
| `MYSQL_HOST` | MySQL server hostname |
| `MYSQL_PORT` | MySQL server port |
| `DJANGO_SECURE_SSL_REDIRECT` | Controls HTTPS redirects |
| `DJANGO_HSTS_SECONDS` | HTTP Strict Transport Security duration |

For production, set `DJANGO_DEBUG=False`, use a unique secret key, configure the correct allowed hosts, and use the HTTPS site origin. Do not copy example passwords into a real deployment.

## Database Setup

### SQLite

Leave `MYSQL_DATABASE` empty if the project settings are configured to use SQLite. Django will use the local database file configured by the project.

### MySQL

Set the MySQL connection variables in `.env`, then create the database:

```sql
CREATE DATABASE everydayinfo
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Use your actual database name, username, password, and host.

## Run the Project

Apply migrations:

```bash
python manage.py migrate
```

If you are setting up the article application for the first time, follow the migration files and project-specific setup instructions. Do not run a second migration command for the same app unless your project requires it.

Create an administrator:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

Open the local website:

- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Publishing Articles

1. Open `/admin/`.
2. Sign in with a Django administrator account.
3. Open Categories and create or review topic categories.
4. Open Articles and choose Add Article.
5. Enter the title, introduction, excerpt, category, and article body.
6. Upload or select a featured image.
7. Set the publication status.
8. Complete the SEO fields.
9. Add author, reviewer, and source information only when it is genuine.
10. Save and publish the article.

### Article SEO fields

Depending on the model and admin configuration, article SEO fields can include:

- SEO title and description
- Canonical URL override
- `noindex` setting
- Open Graph title and description
- Social image
- Search intent
- Research keywords
- Legacy import reference

Use accurate metadata. Do not invent authors, reviewers, credentials, statistics, or professional endorsements.

## Homepage Configuration

Homepage settings are managed through Django Admin where configured. Available settings may include:

- Hero title
- Hero image
- SEO title and description
- Canonical URL
- Open Graph title and description
- Social image
- `noindex` setting

## Search

The public search route is:

```text
/search/?q=your+search+term
```

The project search implementation may search article fields such as title, introduction, excerpt, body, category, and research keywords. Search pages are configured as `noindex` and excluded from normal sitemap output in the supplied project documentation.

## Public Routes

| Route | Purpose |
| --- | --- |
| `/` | Homepage |
| `/search/` | Article search |
| `/description/<slug>/` | Published article detail page |
| `/guide/<pk>/` | Legacy guide URL / redirect |
| `/category/<slug>/` | Category article hub |
| `/tool/` | Tools page |
| `/about/` | About page |
| `/trending/` | Trending articles |
| `/veterinary-disclaimer/` | Veterinary disclaimer |
| `/affiliate-disclosure/` | Affiliate disclosure |
| `/admin/` | Django administration |
| `/sitemap.xml` | XML sitemap |
| `/robots.txt` | Robots policy |
| `/tinymce/` | TinyMCE integration |

Routes can change as the application evolves; verify `confi/urls.py` for the current URL configuration.

## Legacy Content Migration

The project documentation describes a management command for synchronizing legacy content into the unified article model.

Before running a production migration:

1. Back up the database.
2. Back up uploaded media.
3. Test migrations on a staging copy.
4. Run the legacy import command only after verifying its options and expected behavior.
5. Review imported content.
6. Verify internal links and images.
7. Verify publication status and SEO metadata.
8. Remove or quarantine unsuitable legacy content.

The documented command is:

```bash
python manage.py sync_legacy_content
```

Legacy URLs under `/guide/<pk>/` may redirect to the corresponding unified article URL when a matching article is available.

## Tailwind CSS

Install JavaScript dependencies:

```bash
npm install
```

Build the CSS bundle:

```bash
npm run build:css
```

Run the Tailwind watcher during development:

```bash
npm run dev:css
```

CSS source files documented for this project:

- `static/css/tailwind.css`
- `static/css/styles.css`
- `static/css/dog-care.css`
- `static/css/forms.css`
- `static/css/homepage-image.css`

Check `package.json` for the exact scripts available in your current checkout.

## Tests and Verification

Run Django's system checks:

```bash
python manage.py check
```

Run deployment checks:

```bash
python manage.py check --deploy
```

Check migration files:

```bash
python manage.py makemigrations --check --dry-run
```

Run the test suite:

```bash
python manage.py test
```

Run tests for the article application:

```bash
python manage.py test artical
```

## Production Deployment Notes

Production deployment depends on your hosting provider and server configuration. The following is a checklist, not a one-size-fits-all deployment script.

1. Configure production environment variables and secrets.
2. Set `DJANGO_DEBUG=False`.
3. Set the correct `DJANGO_ALLOWED_HOSTS` and canonical `SITE_URL`.
4. Install dependencies from `requirements.txt`.
5. Back up the database and media directory.
6. Apply migrations during a planned deployment.
7. Run the legacy content command only if required.
8. Run `collectstatic` if the hosting setup uses Django-collected static files.
9. Configure the hosting server to serve static and media files correctly.
10. Configure HTTPS and forwarded protocol settings.
11. Verify homepage, article pages, category pages, search, admin, sitemap, robots, and media.
12. Review security headers and logs.

Example commands that may be relevant to a conventional deployment:

```bash
python -m pip install -r requirements.txt
python manage.py check --deploy
python manage.py migrate
python manage.py collectstatic --no-input
python manage.py createsuperuser
```

A WSGI server such as Gunicorn is not included in the supplied dependency list unless you add it separately. Follow your host's supported Django deployment method.

## Data Backups

### SQLite

Stop the application before making a simple file copy:

```bash
cp db.sqlite3 db.sqlite3.backup
```

Use the actual database path configured by your project. Do not copy a live SQLite database while writes are active.

### MySQL

```bash
mysqldump --single-transaction --routines --triggers \
  -u database_user -p everydayinfo > everydayinfo.sql
```

Back up uploaded media separately. Restore database and media backups together when recovering the site.

## Security Checklist

- Use a unique production secret key.
- Set `DJANGO_DEBUG=False` in production.
- Restrict `DJANGO_ALLOWED_HOSTS`.
- Use HTTPS.
- Configure HTTPS redirects and proxy forwarding correctly.
- Use strong administrator passwords.
- Keep Django and dependencies updated.
- Never commit `.env`, database files, or private credentials.
- Back up the database and media before migrations.
- Do not expose media that should remain private.

## SEO Checklist

- Set the canonical `SITE_URL`.
- Verify the canonical domain.
- Verify `/robots.txt` and `/sitemap.xml`.
- Submit the sitemap to Google Search Console.
- Verify article and breadcrumb structured data.
- Check Open Graph images.
- Review imported legacy content before indexing.
- Add accurate author and source information.
- Use unique, descriptive titles and descriptions.
- Check mobile responsiveness.
- Test internal links and redirects.
- Monitor Search Console indexing and crawl reports.

## Editorial Notes

- Review production content for accuracy.
- Review imported legacy content before further indexing.
- Keep disclosure pages aligned with the actual services and relationships on the site.
- Enter real author, reviewer, and source information in the admin.
- Ensure contact details and data-retention statements match the live hosting configuration.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make a focused change.
4. Run Django checks and relevant tests.
5. Test desktop and mobile layouts.
6. Submit a pull request.

Example:

```bash
git checkout -b feature/improved-article-layout
python manage.py test
python manage.py makemigrations --check --dry-run
git add .
git commit -m "Improve article layout"
git push origin feature/improved-article-layout
```

## License

No license is currently specified in this repository. Add a license before permitting reuse or distribution of the source code.
