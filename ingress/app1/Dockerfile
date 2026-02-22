FROM nginx:alpine

# Create app1 directory
RUN mkdir -p /usr/share/nginx/html/app1

# Root page (optional)
COPY index.html /usr/share/nginx/html/index.html

# App1 page
COPY index.html /usr/share/nginx/html/app1/index.html

EXPOSE 80

