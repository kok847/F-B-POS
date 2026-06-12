FROM node:18 AS build
WORKDIR /app
# copy package files first for caching
COPY package.json package-lock.json* ./
# copy the rest of the frontend files (index.html, src, public, etc.)
COPY . ./
# use npm install to tolerate missing package-lock.json during Docker build
RUN npm install --legacy-peer-deps --no-audit --no-fund
RUN npm run build

FROM nginx:stable-alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
