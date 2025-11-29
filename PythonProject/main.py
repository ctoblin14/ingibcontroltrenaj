from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import pickle
import os

if os.path.exists('answers.txt'):
    answers = pickle.load(open('answers.txt', 'rb'))
else:
    answers = []

app = FastAPI()



app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static",
    headers={
        "Cache-Control": "no-cache, no-store, must-revalidate",
        "Pragma": "no-cache",
        "Expires": "0"
    }
)


@app.middleware("http")
async def add_cache_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

templates = Jinja2Templates(directory="html")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return (templates.TemplateResponse
            ("index.html", context=
            {"request": request, "my_first_header": "42"}))

@app.post("/sendForm")
async def send_form(request: Request):
    form = await request.form()
    data_from_from = dict(form.items())
    answers.append(data_from_from)
    pickle.dump(answers, open('answers.txt', 'wb'))


@app.get("/answers")
async def get_answers(request: Request):
    return (templates.TemplateResponse
            ("answers.html", context=
            {"request": request, "data_items": answers}))

@app.get('/shulte')
async def shulte(request: Request):
    return templates.TemplateResponse("shulte.html", context=
    {"request": request})
