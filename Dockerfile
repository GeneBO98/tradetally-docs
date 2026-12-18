FROM python:3.11-slim AS build
WORKDIR /docs
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY mkdocs.yml build.sh check_urls.py ./
COPY docs/ docs/
COPY overrides/ overrides/
RUN bash build.sh

FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /docs/site/ /srv/docs/
RUN nginx -t
EXPOSE 8000
