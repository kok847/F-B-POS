# POS Prototype (Food & Beverage) — Quick README

This workspace contains:
- `backend` — Spring Boot service (incomplete, may not build on your machine)
- `frontend` — React app (full; also a static mock in `frontend/mock`)
- `dev_server` — lightweight Flask stub you can run locally for testing

Show the mock UI (fastest, no build):

1. Serve the static mock:

```powershell
cd frontend/mock
python -m http.server 8000
# open http://localhost:8000
```

2. Try the UI: create/mock products, place mock orders, and click "Get Recommendations" (enter `alice` as user).

Run the lightweight local API (Flask stub):

1. Install Python deps and start the stub server:

```powershell
python -m pip install -r dev_server/requirements.txt
python dev_server/app.py
# opens API on http://localhost:5000
```

2. Start the frontend dev server (optional) and point to the stub API:

```powershell
cd frontend
npm ci
npm run dev
# open the Vite URL (e.g. http://localhost:5173)
```

The frontend is configured to call `http://localhost:5000/api` by default when using the stub.

Using the real backend (optional):

- To build/run the Java backend you need Maven and Java 17. If Docker is available you can attempt `docker compose up --build` but the Java build may require fixing on some systems.
- If you run the Java backend on `http://localhost:8080`, update `frontend/src/api.js` baseURL to `http://localhost:8080/api`.

Quick API endpoints (stub or real):
- `GET /api/products` — list products
- `POST /api/products` — create product
- `POST /api/orders?userId=alice` — create order and record purchases for recommender
- `GET /api/recommendations?userId=alice` — get top recommendations

If you want, I can:
- Help fix the Java/Maven build so the Spring Boot backend runs locally or in Docker.
- Add a small README section showing how to switch the frontend between mock/stub/real backends.

