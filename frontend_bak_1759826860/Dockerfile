FROM node:20-alpine AS build
WORKDIR /app
COPY package.json /app/
RUN npm install --no-audit --no-fund
COPY . /app
RUN npm run build

FROM node:20-alpine
WORKDIR /app
ENV NITRO_PORT=3000 NITRO_HOST=0.0.0.0
COPY --from=build /app/.output /app/.output
EXPOSE 3000
CMD ["node",".output/server/index.mjs"]
