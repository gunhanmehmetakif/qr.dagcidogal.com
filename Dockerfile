# qr.dagcidogal.com — statik sayfalar (Coolify üzerinde çalışır)
FROM nginx:1.27-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf

WORKDIR /usr/share/nginx/html
RUN rm -rf ./*
COPY . .
RUN rm -f nginx.conf

EXPOSE 80
