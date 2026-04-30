# Используем официальный образ Node.js
FROM node:18-alpine

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Копируем файлы package.json и package-lock.json
COPY package*.json ./

# Устанавливаем зависимости
RUN npm install

# Копируем остальные файлы приложения
COPY . .

# Сообщаем Docker, что контейнер будет слушать порт 9999
EXPOSE 9999

# Команда для запуска приложения
CMD ["npm", "start"]