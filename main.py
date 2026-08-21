from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from sqlalchemy import String, Integer, create_engine
from dotenv import load_dotenv
import os

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_PASSWORD")

load_dotenv()

password = os.getenv("DATABASE_PASSWORD")

DATABASE_URL = f"postgresql+psycopg://postgres:{password}@localhost:5432/fastapidemo_db"

engine = create_engine(DATABASE_URL)

templates = Jinja2Templates(directory="templates")

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


class FormData(BaseModel):
    name: str
    age: int
    language: str
    random_number: int

class Base(DeclarativeBase):
    pass


class UserData(Base):
    __tablename__ = "user_data"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    age: Mapped[int] = mapped_column(Integer)
    language: Mapped[str] = mapped_column(String(20))
    random_number: Mapped[int] = mapped_column(Integer)
    sound: Mapped[str] = mapped_column(String(20))



@app.post("/save")
def save_data(data: FormData):

    

    match data.random_number % 3:
        case 0: audio_file = "mixkit-audio.wav"
        case 1: audio_file = "mixkit-cartoon.wav"
        case 2: audio_file = "mixkit-intro-transition.wav"

    new_user = UserData(
        name=data.name,
        age=data.age,
        language=data.language,
        random_number=data.random_number,
        sound=audio_file
    )

    with Session(engine) as session:
        session.add(new_user)
        session.commit()

    return {
        "message": "Data saved",
        "audio_file": audio_file
    }