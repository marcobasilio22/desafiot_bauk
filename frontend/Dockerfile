FROM node:18-alpine

WORKDIR /app

COPY frontend/package*.json ./
RUN npm install

COPY frontend/ .
RUN npm run build

RUN npm install serve

EXPOSE 3000

CMD ["npx", "serve", "-s", "dist", "-l", "3000"]
