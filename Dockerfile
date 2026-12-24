# syntax=docker/dockerfile:1
# 靜態站, 沒有建置步驟: 網站內容由 .dockerignore 篩選後直接進 image.
ARG NGINX_VERSION=1.29-alpine

FROM nginx:${NGINX_VERSION} AS build
WORKDIR /home/app/src
COPY . .
RUN mkdir -p /home/app/out \
 && mv config/nginx.conf /home/app/out/nginx.conf \
 && rmdir config \
 && cp -a . /home/app/out/html \
 && printf '%s\n' '#!/bin/sh' 'exec nginx -c /home/app/out/nginx.conf -g "daemon off;"' > /home/app/out/entrypoint.sh \
 && chmod +x /home/app/out/entrypoint.sh

FROM nginx:${NGINX_VERSION}
ARG APP_UID=10001
ARG APP_GID=10001
RUN u=$(awk -F: -v id="${APP_UID}" '$3 == id {print $1}' /etc/passwd) && { [ -z "$u" ] || deluser "$u"; } \
 && g=$(awk -F: -v id="${APP_GID}" '$3 == id {print $1}' /etc/group) && { [ -z "$g" ] || delgroup "$g"; } \
 && addgroup -g ${APP_GID} app \
 && adduser -u ${APP_UID} -G app -h /home/app -D app \
 && install -d -o app -g app /home/app/.config/bizshuk.github.io/data /home/app/.config/bizshuk.github.io/logs \
 && printf '{}\n' > /home/app/.config/bizshuk.github.io/settings.json \
 && chown app:app /home/app/.config/bizshuk.github.io/settings.json
WORKDIR /home/app
COPY --from=build --chown=app:app /home/app/out ./out
RUN ln -s /home/app/out/entrypoint.sh /home/app/app && chown -h app:app /home/app/app
EXPOSE 8329
USER app
ENTRYPOINT ["/home/app/app"]
