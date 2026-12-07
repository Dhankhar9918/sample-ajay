
FROM nginx:alpine

# Remove default Nginx HTML files
RUN rm -rf /usr/share/nginx/html/*

# Copy application code
COPY index.html /usr/share/nginx/html/index.html

# Expose application port
EXPOSE 5000

# Start Nginx
CMD ["nginx", "-g", "daemon off;"]
