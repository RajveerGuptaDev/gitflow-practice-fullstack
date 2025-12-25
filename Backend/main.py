from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Github practice backend is running!"}


@app.post("/signup")
def signup(user: dict):
    return {"status": "signup success", "user": user}
