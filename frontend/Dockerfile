# frontend/Dockerfile
FROM node:20-alpine

WORKDIR /app

# Copy package files and install dependencies
COPY package.json yarn.lock ./
RUN yarn install --frozen-lockfile || npm install

# Copy source code
COPY . .

# Expose Vite dev server port
EXPOSE 5173

# Start frontend
CMD ["npm", "run", "dev", "--", "--host"]
