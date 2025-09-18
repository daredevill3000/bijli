from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import init_db, insert_resume, insert_questions, insert_results, get_latest_resume
from gemini_service import generate_questions, evaluate_answers
from resume_analyzer import extract_text_from_pdf
import shutil, os, json

app = FastAPI()

# Enable CORS for frontend (React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create temp folder if not exists
os.makedirs("temp", exist_ok=True)


@app.on_event("startup")
def startup_event():
    init_db()


# -------------------------------
# 1) Resume upload (keep as Form + File)
# -------------------------------
@app.post("/upload_resume")
async def upload_resume(file: UploadFile, job_description: str = Form(...)):
    file_location = f"temp/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text_from_pdf(file_location)
    resume_id = insert_resume(file.filename, resume_text, job_description)
    return {"resume_id": resume_id, "message": "Resume uploaded successfully"}


# -------------------------------
# 2) Generate test (accept JSON instead of Form)
# -------------------------------
class GenerateTestRequest(BaseModel):
    resume_id: int

@app.post("/generate_test")
def create_test(req: GenerateTestRequest):
    resume = get_latest_resume(req.resume_id)
    if not resume:
        return {"error": "Resume not found"}

    role = resume["job_description"] or "General Role"
    skills = resume["text"][:500] if resume["text"] else "general skills"

    questions = generate_questions(role, skills)
    insert_questions(req.resume_id, role, resume["job_description"], json.dumps(questions))
    return {"test": questions}


# -------------------------------
# 3) Submit test (accept JSON instead of Form)
# -------------------------------
class SubmitTestRequest(BaseModel):
    resume_id: int
    answers: dict

@app.post("/submit_test")
def submit_test(req: SubmitTestRequest):
    resume = get_latest_resume(req.resume_id)
    if not resume:
        return {"error": "Resume not found"}
    if not resume.get("questions"):
        return {"error": "No questions generated for this resume"}

    questions = json.loads(resume["questions"])

    feedback = evaluate_answers(req.answers, questions)
    insert_results(req.resume_id, json.dumps(req.answers), json.dumps(feedback))
    return {"feedback": feedback}
