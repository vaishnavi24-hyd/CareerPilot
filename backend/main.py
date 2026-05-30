from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Depends
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

from sqlalchemy.orm import Session

import shutil
import os

from database import get_db

from models import User

from schemas import (
    UserCreate,
    UserLogin
)

from auth import (
    hash_password,
    verify_password,
    create_access_token
)

from resume_parser import (
    extract_text_from_pdf
)

from skills import (
    extract_skills
)

from ats_analyzer import (
    calculate_ats_score
)

from ai_analyzer import (
    analyze_resume_with_ai
)

from vector_store import (
    store_resume_embedding
)

from job_matcher import (
    store_jobs,
    match_jobs
)

from roadmap_generator import (
    generate_career_roadmap
)

from skill_gap import (
    analyze_skill_gap
)

from chatbot import (
    career_chat
)

from interview_coach import (
    generate_interview_questions,
    evaluate_interview_answer
)

from real_jobs import (
    fetch_real_jobs
)

app = FastAPI()

# =========================
# CORS
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# UPLOADS
# =========================

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

# =========================
# INIT SAMPLE JOBS
# =========================

store_jobs()


@app.get("/")
def home():

    return {
        "message":
        "AI Career Platform Backend Running"
    }


# =========================
# SIGNUP
# =========================

@app.post("/signup")

def signup(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        return {
            "message":
            "User already exists"
        }

    hashed_password = hash_password(
        user.password
    )

    new_user = User(
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message":
        "User created successfully"
    }


# =========================
# LOGIN
# =========================

@app.post("/login")

def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:

        return {
            "message":
            "Invalid email"
        }

    valid_password = verify_password(
        user.password,
        db_user.password
    )

    if not valid_password:

        return {
            "message":
            "Invalid password"
        }

    token = create_access_token(
        data={
            "sub": db_user.email
        }
    )

    return {

        "access_token":
        token,

        "token_type":
        "bearer"
    }


# =========================
# RESUME ANALYSIS
# =========================

@app.post("/upload-resume")

async def upload_resume(
    file: UploadFile = File(...),
    target_role: str = "AI Engineer"
):

    # SAVE FILE

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # EXTRACT TEXT

    extracted_text = extract_text_from_pdf(
        file_path
    )

    # SKILLS

    skills = extract_skills(
        extracted_text
    )

    # ATS

    ats_result = calculate_ats_score(
        extracted_text,
        skills
    )

    # AI ANALYSIS

    ai_analysis = analyze_resume_with_ai(
        extracted_text
    )

    # VECTOR STORE

    embedding_result = store_resume_embedding(
        extracted_text,
        file.filename
    )

    # JOB MATCHING

    job_matches = match_jobs(
        extracted_text
    )

    # ROADMAP

    career_roadmap = generate_career_roadmap(
        extracted_text,
        skills
    )

    # SKILL GAP

    skill_gap_analysis = analyze_skill_gap(
        extracted_text,
        target_role
    )

    return {

        "filename":
        file.filename,

        "message":
        "Resume uploaded successfully",

        "skills":
        skills,

        "ats_analysis":
        ats_result,

        "ai_analysis":
        ai_analysis,

        "embedding_status":
        embedding_result,

        "job_matches":
        job_matches,

        "career_roadmap":
        career_roadmap,

        "skill_gap_analysis":
        skill_gap_analysis,

        "resume_text":
        extracted_text
    }


# =========================
# CHATBOT
# =========================

@app.post("/career-chat")

async def career_chatbot(
    question: str,
    resume_text: str = ""
):

    response = career_chat(
        question,
        resume_text
    )

    return {
        "response":
        response
    }


# =========================
# INTERVIEW QUESTIONS
# =========================

@app.post("/generate-interview")

async def generate_interview(
    target_role: str
):

    questions = generate_interview_questions(
        target_role
    )

    return {
        "questions":
        questions
    }


# =========================
# INTERVIEW EVALUATION
# =========================

@app.post("/evaluate-answer")

async def evaluate_answer(
    question: str,
    answer: str
):

    evaluation = evaluate_interview_answer(
        question,
        answer
    )

    return {
        "evaluation":
        evaluation
    }


# =========================
# REAL JOB SEARCH
# =========================

@app.get("/real-jobs")

async def get_real_jobs(
    target_role: str
):

    jobs = fetch_real_jobs(
        target_role
    )

    return {
        "jobs":
        jobs
    }