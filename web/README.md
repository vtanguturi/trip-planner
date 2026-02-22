# Web — React + Vite Frontend

## First-time setup
```bash
cd web
npm install
```

## Run dev server
```bash
npm run dev   # → http://localhost:5173
```

Vite proxies all `/api/*` calls to `http://localhost:8000` automatically.
Make sure the FastAPI server is running first (`python main.py` from project root).
