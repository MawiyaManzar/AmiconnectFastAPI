from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator, HttpUrl, ConfigDict
from enum import Enum
from typing import List, Optional, Dict, Set
from datetime import datetime

# -------------------------------------------------------------------------
# 1. Enums (Comprehensive List)
# -------------------------------------------------------------------------

class Gender(str, Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHERS = "Others"

class ConnectionType(str, Enum):
    STUDY_PARTNER = "Study Partner"
    PROJECT_COLLAB = "Project Collaboration"
    GENERAL = "General"
    FRIENDSHIP = "Friendship"

class Stream(str, Enum):
    ENGINEERING = "Engineering & Technology"
    MANAGEMENT = "Management & Business"
    FOREIGN_LANGUAGES = "Foreign Languages"
    VOCATIONAL = "Vocational & Skill Development"
    COMPUTER_APPS = "Computer Applications & IT"
    LAW = "Law"
    ARTS_HUMANITIES = "Arts, Humanities & Social Sciences"
    DIPLOMAS = "Diplomas & PG Diplomas"
    DESIGN = "Design, Architecture & Planning"
    HEALTH = "Health & Allied Sciences"
    EDUCATION = "Education"
    SCIENCE = "Science & Doctoral Research"

class Department(str, Enum):
    # --- Engineering & Technology ---
    BTECH_CSE = "B.Tech in Computer Science & Engineering"
    BTECH_CIVIL = "B.Tech in Civil Engineering"
    BTECH_MECH = "B.Tech in Mechanical Engineering"
    BTECH_AERO = "B.Tech in Aerospace Engineering"
    BTECH_AUTO = "B.Tech in Automobile Engineering"
    BTECH_BIO = "B.Tech in Biotechnology"
    BTECH_EEE = "B.Tech in Electrical & Electronics Engineering"
    BTECH_ECE = "B.Tech in Electronics & Communication Engineering"
    BTECH_SOLAR = "B.Tech in Solar & Alternate Energy"
    BTECH_AI = "B.Tech in Artificial Intelligence"
    BTECH_ROBOTICS = "B.Tech in Robotics"
    BTECH_MTECH_DUAL = "B.Tech + M.Tech (Integrated Dual Degree)"
    BTECH_MBA_DUAL = "B.Tech + MBA (Integrated Dual Degree)"
    MTECH_CSE = "M.Tech in Computer Science & Engineering"
    MTECH_DATA = "M.Tech in Data Science"
    MTECH_CYBER = "M.Tech in Cyber Security"
    MTECH_AUTO = "M.Tech in Automobile Engineering"
    MTECH_AVIONICS = "M.Tech in Avionics"
    MTECH_SOLAR = "M.Tech in Solar & Alternate Energy"
    MTECH_VLSI = "M.Tech in VLSI Design"
    MTECH_ENV = "M.Tech in Environmental Engineering"
    PHD_ENG = "Ph.D. in Engineering (CSE, ME, ECE, Civil)"
    PHD_AERO = "Ph.D. in Aerospace Engineering"
    PHD_NUCLEAR = "Ph.D. in Nuclear Science & Technology"

    # --- Management & Business ---
    BBA_GEN = "BBA (General)"
    BBA_IB = "BBA (International Business)"
    BBA_FAMILY = "BBA (Family Business & Entrepreneurship)"
    BBA_FIN = "BBA (Financial Services)"
    BBA_ANALYTICS = "BBA (Business Intelligence & Data Analytics)"
    BHM = "Bachelor of Hotel Management (BHM)"
    BCOM = "B.Com (Hons)"
    MBA_GEN = "MBA (General)"
    MBA_IB = "MBA (International Business)"
    MBA_MKT = "MBA (Marketing & Sales)"
    MBA_HR = "MBA (Human Resource Management)"
    MBA_FIN = "MBA (Finance)"
    MBA_SUPPLY = "MBA (Supply Chain Management)"
    MBA_ENT = "MBA (Entrepreneurship)"
    MBA_CONST = "MBA (Construction Project Management)"
    MBA_EXEC = "Executive MBA (Part-Time/Working Professionals)"
    PHD_MGMT = "Ph.D. in Management"
    PHD_COMM = "Ph.D. in Commerce"
    PHD_LOGISTICS = "Ph.D. in Logistics & Supply Chain Management"

    # --- Foreign Languages ---
    BA_FRENCH = "B.A. (Hons) in French"
    BA_GERMAN = "B.A. (Hons) in German"
    BA_SPANISH = "B.A. (Hons) in Spanish"
    MA_FRENCH = "M.A. in French"
    MA_GERMAN = "M.A. in German"
    MA_SPANISH = "M.A. in Spanish"

    # --- Vocational ---
    BVOC_CONST = "B.Voc in Building Construction Technology"
    BVOC_POWER = "B.Voc in Power Distribution Management"
    BVOC_REFRIG = "B.Voc in Refrigeration & Air Conditioning"
    BVOC_SOFT = "B.Voc in Software Development"

    # --- Computer Applications & IT ---
    BCA = "BCA (Bachelor of Computer Applications)"
    BSC_IT = "B.Sc. in Information Technology"
    MCA = "MCA (Master of Computer Applications)"
    MSC_NETWORK = "M.Sc. in Network Technology & Management"

    # --- Law ---
    BA_LLB = "B.A. LL.B. (Hons)"
    BBA_LLB = "B.B.A. LL.B. (Hons)"
    BCOM_LLB = "B.Com. LL.B. (Hons)"
    LLM_CORP = "LL.M. (Corporate Law)"
    LLM_CRIM = "LL.M. (Criminal Law)"
    LLM_FAM = "LL.M. (Family Law)"
    LLM_CONST = "LL.M. (Constitutional Law)"
    PHD_LAW = "Ph.D. in Law"

    # --- Arts, Humanities & Social Sciences ---
    BA_ENG = "B.A. (Hons) in English"
    BA_ECO = "B.A. (Hons) in Economics"
    BA_HIS = "B.A. (Hons) in History"
    BA_POL = "B.A. (Hons) in Political Science"
    BA_PSYCH = "B.A. (Hons) in Psychology"
    BA_SOCIO = "B.A. (Hons) in Sociology"
    BA_PHIL = "B.A. (Hons) in Philosophy"
    BA_JMC = "B.A. in Journalism & Mass Communication"
    MA_ENG = "M.A. in English"
    MA_ECO = "M.A. in Economics"
    MA_POL = "M.A. in Political Science"
    MA_CLIN_PSYCH = "M.A. in Clinical Psychology"
    MA_COUNS_PSYCH = "M.A. in Counseling Psychology"
    MA_JMC = "M.A. in Journalism & Mass Communication"
    MSW = "Master of Social Work (MSW)"

    # --- Diplomas & PG Diplomas ---
    DIP_OFFICE = "Diploma in Modern Office Management"
    DIP_ELEC = "Diploma in Electronic Manufacturing Services"
    DIP_ART = "Diploma in Clinical Art"
    DIP_FASHION = "Diploma in Fashion Designing"
    PGD_VIRO = "PG Diploma in Clinical Virology and Immunology"
    PGD_ONCO = "PG Diploma in Psycho-Oncology"
    PGD_DISASTER = "PG Diploma in Disaster Management"
    PGD_CLIMATE = "PG Diploma in Climate Change and Mitigation"
    PGD_COUNS = "PG Diploma in Counselling Psychology"
    PGD_YOGA = "PG Diploma in Yoga Therapy"

    # --- Design, Architecture & Planning ---
    BARCH = "B.Arch (Bachelor of Architecture)"
    BDES_FASHION = "B.Des (Fashion Design)"
    BDES_COMM = "B.Des (Communication Design)"
    BDES_PROD = "B.Des (Product Design)"
    BDES_INT = "B.Des (Interior Design)"
    BPLAN = "B.Plan (Bachelor of Planning)"
    BFA = "BFA (Bachelor of Fine Arts)"
    MARCH = "M.Arch (Master of Architecture)"
    MDES = "M.Des (Master of Design)"
    MPLAN = "M.Plan (Master of Planning)"
    MFA = "MFA (Master of Fine Arts)"

    # --- Health & Allied Sciences ---
    BPHARMA = "B.Pharma (Bachelor of Pharmacy)"
    BPT = "BPT (Bachelor of Physiotherapy)"
    BSC_DIET = "B.Sc. in Dietetics & Applied Nutrition"
    BSC_CLIN_PSYCH = "B.Sc. in Clinical Psychology"
    MPHARMA_CEUTICS = "M.Pharma (Pharmaceutics)"
    MPHARMA_COLOGY = "M.Pharma (Pharmacology)"
    MPT = "MPT (Master of Physiotherapy - Neuro/Sports/Ortho)"
    MPH = "Master of Public Health (MPH)"
    MOT = "Master of Occupational Therapy"

    # --- Education ---
    BED = "B.Ed. (Bachelor of Education)"
    BELED = "B.El.Ed. (Bachelor of Elementary Education)"
    MED = "M.Ed. (Master of Education)"

    # --- Science & Doctoral Research ---
    BSC_PHYSICS = "B.Sc. (Hons) in Physics"
    BSC_CHEM = "B.Sc. (Hons) in Chemistry"
    BSC_MATH = "B.Sc. (Hons) in Mathematics"
    BSC_FORENSIC = "B.Sc. (Hons) in Forensic Science"
    BSC_ANTHRO = "B.Sc. (Hons) in Anthropology"
    BSC_GEO = "B.Sc. (Hons) in Geology"
    MSC_PHYSICS = "M.Sc. in Applied Physics"
    MSC_CHEM = "M.Sc. in Applied Chemistry"
    MSC_FORENSIC = "M.Sc. in Forensic Science"
    MSC_ENV = "M.Sc. in Environmental Science"
    MSC_FOOD = "M.Sc. in Food Technology"
    PHD_BIO = "Ph.D. in Biotechnology"
    PHD_NANO = "Ph.D. in Nanotechnology"
    PHD_MICRO = "Ph.D. in Microbial Technology"
    PHD_ONCO = "Ph.D. in Cellular & Molecular Oncology"
    PHD_IMMUNO = "Ph.D. in Immunology"
    PHD_FORENSIC = "Ph.D. in Forensic Science"
    PHD_ENV = "Ph.D. in Environmental Science"

# -------------------------------------------------------------------------
# 2. Logic: Stream -> Department Mapping
# -------------------------------------------------------------------------

# This dictionary maps every Stream to the set of valid Departments for that stream.
STREAM_MAPPING: Dict[Stream, Set[Department]] = {
    Stream.ENGINEERING: {
        Department.BTECH_CSE, Department.BTECH_CIVIL, Department.BTECH_MECH, Department.BTECH_AERO,
        Department.BTECH_AUTO, Department.BTECH_BIO, Department.BTECH_EEE, Department.BTECH_ECE,
        Department.BTECH_SOLAR, Department.BTECH_AI, Department.BTECH_ROBOTICS, Department.BTECH_MTECH_DUAL,
        Department.BTECH_MBA_DUAL, Department.MTECH_CSE, Department.MTECH_DATA, Department.MTECH_CYBER,
        Department.MTECH_AUTO, Department.MTECH_AVIONICS, Department.MTECH_SOLAR, Department.MTECH_VLSI,
        Department.MTECH_ENV, Department.PHD_ENG, Department.PHD_AERO, Department.PHD_NUCLEAR
    },
    Stream.MANAGEMENT: {
        Department.BBA_GEN, Department.BBA_IB, Department.BBA_FAMILY, Department.BBA_FIN,
        Department.BBA_ANALYTICS, Department.BHM, Department.BCOM, Department.MBA_GEN,
        Department.MBA_IB, Department.MBA_MKT, Department.MBA_HR, Department.MBA_FIN,
        Department.MBA_SUPPLY, Department.MBA_ENT, Department.MBA_CONST, Department.MBA_EXEC,
        Department.PHD_MGMT, Department.PHD_COMM, Department.PHD_LOGISTICS
    },
    Stream.FOREIGN_LANGUAGES: {
        Department.BA_FRENCH, Department.BA_GERMAN, Department.BA_SPANISH,
        Department.MA_FRENCH, Department.MA_GERMAN, Department.MA_SPANISH
    },
    Stream.VOCATIONAL: {
        Department.BVOC_CONST, Department.BVOC_POWER, Department.BVOC_REFRIG, Department.BVOC_SOFT
    },
    Stream.COMPUTER_APPS: {
        Department.BCA, Department.BSC_IT, Department.MCA, Department.MSC_NETWORK
    },
    Stream.LAW: {
        Department.BA_LLB, Department.BBA_LLB, Department.BCOM_LLB,
        Department.LLM_CORP, Department.LLM_CRIM, Department.LLM_FAM, Department.LLM_CONST,
        Department.PHD_LAW
    },
    Stream.ARTS_HUMANITIES: {
        Department.BA_ENG, Department.BA_ECO, Department.BA_HIS, Department.BA_POL,
        Department.BA_PSYCH, Department.BA_SOCIO, Department.BA_PHIL, Department.BA_JMC,
        Department.MA_ENG, Department.MA_ECO, Department.MA_POL, Department.MA_CLIN_PSYCH,
        Department.MA_COUNS_PSYCH, Department.MA_JMC, Department.MSW
    },
    Stream.DIPLOMAS: {
        Department.DIP_OFFICE, Department.DIP_ELEC, Department.DIP_ART, Department.DIP_FASHION,
        Department.PGD_VIRO, Department.PGD_ONCO, Department.PGD_DISASTER, Department.PGD_CLIMATE,
        Department.PGD_COUNS, Department.PGD_YOGA
    },
    Stream.DESIGN: {
        Department.BARCH, Department.BDES_FASHION, Department.BDES_COMM, Department.BDES_PROD,
        Department.BDES_INT, Department.BPLAN, Department.BFA, Department.MARCH,
        Department.MDES, Department.MPLAN, Department.MFA
    },
    Stream.HEALTH: {
        Department.BPHARMA, Department.BPT, Department.BSC_DIET, Department.BSC_CLIN_PSYCH,
        Department.MPHARMA_CEUTICS, Department.MPHARMA_COLOGY, Department.MPT, Department.MPH, Department.MOT
    },
    Stream.EDUCATION: {
        Department.BED, Department.BELED, Department.MED
    },
    Stream.SCIENCE: {
        Department.BSC_PHYSICS, Department.BSC_CHEM, Department.BSC_MATH, Department.BSC_FORENSIC,
        Department.BSC_ANTHRO, Department.BSC_GEO, Department.MSC_PHYSICS, Department.MSC_CHEM,
        Department.MSC_FORENSIC, Department.MSC_ENV, Department.MSC_FOOD, Department.PHD_BIO,
        Department.PHD_NANO, Department.PHD_MICRO, Department.PHD_ONCO, Department.PHD_IMMUNO,
        Department.PHD_FORENSIC, Department.PHD_ENV
    }
}

# -------------------------------------------------------------------------
# 3. Schemas
# -------------------------------------------------------------------------

class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    gender: Gender
    
    interests: List[str] = Field(..., min_length=1)
    skills: List[str] = Field(..., max_length=10)
    learning_goals: List[str]
    
    stream: Stream
    department: Department
    
    year: int = Field(..., ge=1, le=5) 
    connection_type: ConnectionType
    linkedin_url: Optional[HttpUrl] = None

    model_config = ConfigDict(use_enum_values=True)

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

    @field_validator('email')
    @classmethod
    def validate_amity_email(cls, v: str) -> str:
        if not v.endswith('@s.amity.edu'):
            raise ValueError('Email must be a valid Amity student email (@s.amity.edu)')
        return v

    @model_validator(mode='after')
    def check_stream_department_match(self) -> 'UserCreate':
        stream = self.stream
        dept = self.department
        
        # Check if the selected stream exists in our map (it should always exist)
        if stream not in STREAM_MAPPING:
             raise ValueError(f"Unknown stream: {stream}")

        # Check if the department belongs to the stream
        if dept not in STREAM_MAPPING[stream]:
            raise ValueError(f"The department '{dept}' is not available under the stream '{stream}'.")

        return self

class UserResponse(UserBase):
    id: int 
    created_at: datetime

    model_config = ConfigDict(from_attributes=True, use_enum_values=True)