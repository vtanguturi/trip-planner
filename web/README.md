# Web — React + Vite Frontend

## Setup (run once)
```bash
cd web
npm create vite@latest . -- --template react
npm install
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
npm install @tanstack/react-query react-router-dom axios
```

## Dev
```bash
npm run dev   # runs on localhost:5173, proxies /api → localhost:8000
```

## Vite proxy config (vite.config.js)
```js
export default {
  server: {
    proxy: {
      '/api': 'http://localhost:8000'
    }
  }
}
```
