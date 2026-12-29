FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY seguranca.conf /etc/nginx/seguranca.conf
COPY index.html /usr/share/nginx/html/index.html
COPY en/ /usr/share/nginx/html/en/
COPY es/ /usr/share/nginx/html/es/
COPY privacidade/ /usr/share/nginx/html/privacidade/
COPY novidades/ /usr/share/nginx/html/novidades/
COPY css/ /usr/share/nginx/html/css/
COPY js/ /usr/share/nginx/html/js/
COPY assets/ /usr/share/nginx/html/assets/
COPY robots.txt sitemap.xml llms.txt /usr/share/nginx/html/
EXPOSE 80
