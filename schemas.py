from pydantic import BaseModel, EmailStr
from typing import List, Optional

class SkillBase(BaseModel):
    name: str

class SkillCreate(SkillBase):
    pass

class Skill(SkillBase):
    id: int
    class Config:
        from_attributes = True

class ProjectBase(BaseModel):
    title: str
    description: str

class ProjectCreate(ProjectBase):
    skill_ids: List[int] = []

class Project(ProjectBase):
    id: int
    skills: List[Skill] = []
    class Config:
        from_attributes = True

class ProfileBase(BaseModel):
    name: str
    email: EmailStr

class ProfileCreate(ProfileBase):
    pass

class Profile(ProfileBase):
    id: int
    class Config:
        from_attributes = True 