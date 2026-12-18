# TradeTally Documentation

This repository contains the documentation for TradeTally, built with MkDocs and the Material theme.

## Prerequisites

- Python 3.9+

Install the dependencies listed in `requirements.txt` (MkDocs, Material for MkDocs, PyMdown Extensions, and the minify plugin):

```bash
pip install -r requirements.txt
```

Using a virtual environment is recommended:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Local Development

### Start the docs site

```bash
./serve.sh
```

The site is served at `http://127.0.0.1:8000/docs/` and reloads as you edit.

### Build the static site

```bash
./build.sh
```

Both scripts use `mkdocs` from your `PATH`. You can also override the executable with `MKDOCS_PATH=/path/to/mkdocs`.

## Production

The Docker image builds the site once and serves the generated files with
Nginx on port 8000. Use the image's default command. Overriding it with
`mkdocs serve` would use development URLs and live reload. The public URL is
`https://tradetally.io/docs/`. The proxy can strip or forward the prefix.

The build checks every generated page against its expected canonical URL
and the sitemap before publishing. After updating the container, check
`/docs/sitemap.xml` and a nested page such as `/docs/deployment/admin/`.

## Project Structure

```text
tradetally-docs/
├── .github/workflows/   # Deployment workflow
├── docs/                # Documentation pages (Markdown)
│   ├── assets/          # Images and screenshots
│   ├── deployment/      # Docker, administration, backup and restore
│   ├── features/        # Feature guides
│   ├── getting-started/ # Native installation and API configuration
│   ├── stylesheets/     # Custom CSS
│   ├── usage/           # Importing trades
│   └── index.md         # Overview page
├── overrides/           # Material theme template overrides
├── mkdocs.yml           # Site configuration and navigation
├── requirements.txt     # Python dependencies
├── Dockerfile
├── build.sh
└── serve.sh
```

## Links

- **Live Demo**: https://tradetally.io
- **GitHub**: https://github.com/GeneBO98/tradetally
- **Docker Hub**: https://hub.docker.com/r/potentialmidas/tradetally
- **Forum**: https://tradetally.io/forum
