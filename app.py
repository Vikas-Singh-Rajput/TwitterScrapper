# app.py
import asyncio
from fastapi import FastAPI, Query
from twscrape import API, gather

app = FastAPI()
api: API | None = None

@app.on_event("startup")
async def startup():
    global api
    api = API()  # uses accounts.db in working dir
    # TODO: add a real account here later:
    # cookies = "abc=12; ct0=xyz"
    # await api.pool.add_account("user", "pass", "email@example.com", "email_pass", cookies=cookies)
    # await api.pool.login_all()

@app.get("/search")
async def search(q: str = Query(...), limit: int = 20):
    assert api is not None
    tweets = await gather(api.search(q, limit=limit))
    return [t.dict() for t in tweets]
