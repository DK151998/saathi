# Auth Service

Issues JWT tokens for signup/login. Day 3 scaffold — uses an in-memory dict as fake DB; PostgreSQL integration arrives on Day 6.

## Endpoints

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/health` | None | Liveness probe |
| POST | `/signup` | None | Create account, return JWT |
| POST | `/login` | None | Verify credentials, return JWT |
| GET | `/me` | Bearer | Return current user's email |

## Local dev

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev main.py
```

Open http://localhost:8000/docs for Swagger UI.

## Quick smoke test

```bash
curl -X POST http://localhost:8000/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","password":"secret123"}'
```

## Known limitations (Day 3)

- In-memory DB — data lost on restart
- `SECRET_KEY` hardcoded — Vault integration on Day 22
- No rate limiting — TBD
- No refresh tokens — TBD
