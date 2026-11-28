<<<<<<< HEAD
# Good Dog Guide

A Django 5.2 publication platform for practical dog care and dog ownership guides. It includes a responsive editorial frontend, a flexible article CMS, keyword and source management, centralized page metadata, XML sitemap and robots rules, and preserved legacy URL handlers.

## Requirements

- Python 3.10+ (tested here with Python 3.13) and Django 5.2
- MySQL 8+ and `mysqlclient` for production, or SQLite for local development
- Node.js/npm only if rebuilding the existing Tailwind stylesheet

## Local setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Without `MYSQL_DATABASE`, the project uses `db.sqlite3`. Set `MYSQL_DATABASE` to enable MySQL; `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, and `MYSQL_PORT` configure its connection. Never commit `.env` or real credentials. `DJANGO_SECRET_KEY` is required when `DJANGO_DEBUG=False`.

Environment variables:

| Variable | Purpose |
| --- | --- |
| `DJANGO_DEBUG` | Defaults to `True` for local work; set `False` in production |
| `DJANGO_SECRET_KEY` | Unique secret for production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames |
| `SITE_URL` | Canonical HTTPS origin, without a trailing slash |
| `DJANGO_MEDIA_ROOT` | Optional upload directory override |
| `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, `MYSQL_PORT` | MySQL connection; setting the database name selects MySQL |
| `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_HSTS_SECONDS` | HTTPS and HSTS controls for production |

## Publishing in Django Admin

Create dog topic categories under **Articles → Categories**, then create an **Article**. Django Admin uses the bundled TinyMCE editor for headings, emphasis, lists, blockquotes, links, images with captions, tables, and callout styles. The content is sanitized on save (Bleach is installed from `requirements.txt`). Add alt text for the featured image. Use inline sections to add FAQs, references, gallery images, and 10–15 research keywords. Select a primary keyword and a search intent. Related articles are selected on the article form. Set the status to Published only when the copy is ready. Author and reviewer records are optional; add them only for genuine contributors.

Homepage hero title, image, and SEO can be edited through **Home page** settings. The curated dog topic hubs are seeded by migration and shown in navigation. Newsletter and calculator sections are intentionally absent until working services or accurate tools exist.

## SEO and publishing behavior

Each page supplies metadata to one base template. Article fields include SEO title, description, canonical override, noindex, social image, and search intent. Search pages are noindex. Article and category pages use canonical URLs; set `SITE_URL` so sitemap links and absolute metadata use the production origin. Article JSON-LD is based on the visible article and assigned author data. FAQ content is structured as visible text; no FAQ rich-result promise is made. No meta-keywords tag is emitted.

The sitemap is `/sitemap.xml`; robots rules are at `/robots.txt`. Configure the real `SITE_URL` before deploying. Static and uploaded files use `STATIC_URL`, `STATIC_ROOT` (deployment configuration), `MEDIA_URL`, and the corrected `MEDIA_ROOT`. Serve uploads from a protected media host or web server in production; do not execute uploaded files.

## Data migration and backups

Migrations `artical.0006` onward add a unified Article model and seed dog topic categories. `artical.0007_import_legacy_content` copies old `Content` and `MX1_content` rows into Article while keeping the original tables and records. `artical.0017_restore_legacy_publication` restores formerly public legacy articles to Published status. Run `python manage.py sync_legacy_content` after adding records through either legacy table so they are copied into Article and shown on the site; this command is repeatable and does not overwrite articles already edited in the unified CMS. Legacy `/description/<slug>/` and `/guide/<pk>/` URLs resolve to their copied content; guide URLs redirect permanently to the article URL. No source records are deleted.

The included SQLite file was empty at implementation time; production MySQL data was not available for inspection. Before production rollout, take a database and media backup, run the migrations on a restored staging copy, review imported articles and categories for dog-care relevance and accuracy before deployment. Legacy records that were already public are kept public; use Article status in the unified CMS to unpublish any content that should no longer appear. This project does not automatically decide which legacy content is relevant, and it does not fetch backlink or search-console data.

For SQLite backup, copy the database while the app is stopped. For MySQL, use `mysqldump` and separately back up the media directory. Restore the backup to staging before applying or reversing schema migrations. Legacy models are retained until a later verified cleanup.

## Production deployment

1. Configure MySQL, secret key, allowed hosts, `SITE_URL`, and `DJANGO_DEBUG=False`.
2. Terminate TLS at a trusted proxy; keep `DJANGO_SECURE_SSL_REDIRECT=True` only when proxy configuration correctly signals HTTPS. HSTS defaults to one year when debug is off; validate the HTTPS setup before enabling it for a public domain.
3. Install requirements, run `python manage.py check --deploy`, back up data, and run `python manage.py migrate`.
4. Run `python manage.py collectstatic`; serve static files and user uploads from a web server or object storage.
5. Create an admin account, verify critical routes and forms, then inspect the sitemap and canonical output on the configured domain.

## Development and verification

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test artical
```

Tailwind source files are in `static/css/tailwind.css`; use `npm install` and `npm run build:css` to rebuild `static/css/styles.css`. The Dog Guide design overrides are in `static/css/dog-care.css`.

## Known rollout work

- Production MySQL data, media, domain, search visibility, and backlinks were not available for audit.
- Imported legacy copy requires dog-care editorial review before continued indexing.
- No newsletter provider, ad network, affiliate catalog, or veterinary review service is configured.
- Contact, privacy, and editorial text should be checked against the actual deployed hosting and data-retention practices.
=======
# everydayinfo
>>>>>>> 1fdf152de0fd0967cf69243f1bdd00d29157765a
