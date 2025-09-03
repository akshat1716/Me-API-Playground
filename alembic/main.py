from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import database

# Create database tables
database.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Dependency for DB Session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Health Check ---
@app.get("/health")
def health_check():
    return {"status": "ok"}


# --- Profile Routes ---
@app.post("/profile/", response_model=schemas.Profile)
def create_profile(profile: schemas.ProfileCreate, db: Session = Depends(get_db)):
    db_profile = db.query(models.Profile).filter(models.Profile.email == profile.email).first()
    if db_profile:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_profile = models.Profile(name=profile.name, email=profile.email)
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

@app.get("/profiles/", response_model=List[schemas.Profile])
def get_all_profiles(db: Session = Depends(get_db)):
    return db.query(models.Profile).all()


# --- Skill Routes ---
@app.post("/skills/", response_model=schemas.Skill)
def create_skill(skill: schemas.Skill, db: Session = Depends(get_db)):
    db_skill = models.Skill(name=skill.name)
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill

@app.get("/skills/", response_model=List[schemas.Skill])
def get_all_skills(db: Session = Depends(get_db)):
    return db.query(models.Skill).all()


# --- Project Routes ---
@app.post("/projects/", response_model=schemas.Project)
def create_project(project: schemas.Project, db: Session = Depends(get_db)):
    db_project = models.Project(title=project.title, description=project.description)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@app.get("/projects/", response_model=List[schemas.Project])
def get_all_projects(db: Session = Depends(get_db)):
    return db.query(models.Project).all()