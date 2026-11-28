import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
import time

import logging
logging.getLogger("pypdf").setLevel(logging.ERROR)

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
my_key = os.getenv("GROQ_API_KEY")
if not my_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

client = Groq(api_key=my_key)

model = "qwen/qwen3.8-27b"

def extract_json(text):
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start:end + 1])

from groq import RateLimitError

def call_llm(messages, retries=5):
    for attempt in range(retries):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                response_format=response_format,
                temperature=0,
            )
            return response.choices[0].message.content
        except RateLimitError:
            wait = 15 * (attempt + 1)
            print(f"  Rate limited, waiting {wait}s...")
            time.sleep(wait)
    raise RuntimeError("Still rate limited after retries")

job_description = """SDE-2
at Amazon India
Neeta Singh Mehta's profile picture
Posted by Neeta Singh Mehta
Apply to this job
3 - 8 yrs
₹6L - ₹32L / yr
Bengaluru (Bangalore), Hyderabad, Noida, gurugram, Mumbai, Pune, Delhi, Gurugram, Noida
Skills
Greetings from Amazon...!                                       

 

It is our pleasure in personally inviting you to apply job with Amazon Development Centre India (ADCI). At Amazon we are inclined to hire people with passion for technology and you happened to be one of the shortlisted candidates. Our business is committed to recognizing potential and creating teams that embrace innovation.

 

Please find the Eligible criteria and requirements:

 

Job title                             :             SDE – II (Software Development Engineer)
Role Opportunity            :             Permanent/Full Time/FTE/Regular

Work Location                 :             Hyderabad/Bangalore/ Gurgaon

 

Must Have

Strong Exposure to Data Structures, Algorithms, Coding, System Design (LLD, HLD, OOAD), Distributed systems, problem solving skills, Architecture (MVC/Microservices), logical thinking.
Amazon (ADCI) - If you are looking for an opportunity to solve deep technical problems and build innovative solutions in a fast paced environment working with smart, passionate software developers, this might be the role for you. Amazon’s transportation systems get millions of packages to customers worldwide faster and cheaper while providing world class customer experience – from checkout to shipment tracking to delivery. Our software systems include services that handle thousands or requests per second, make business decisions impacting billions of dollars a year, integrate with a network of small and large carriers worldwide, manage business rules for millions of unique products, and improve experience for millions of online shoppers. With rapid expansion into new geographies, innovations in supply chain, delivery models and customer experience, increasingly complex transportation network, ever expanding selection of products and growing number of shipments worldwide, we have an opportunity to build software that scales the business, leads the industry through innovation and delights millions of customers worldwide.

 

As an SDE, you will develop a deep understanding of our business, work closely with development teams and own the architecture and end-to-end delivery of software components.

About Amazon India:

Amazon teams in India work on complex business challenges to innovate and create efficient solutions that enable various Amazon businesses, including Amazon websites across the world as well as support Payments, Transportation, and Digital products and services like the Kindle family of tablets, e-readers and the store. We are proud to have some of the finest talent and strong leaders with proven experience working to make Amazon the Earth’s most customer-centric company.

We made our foray into the Indian market with the launch of Junglee.com, enabling retailers in India to advertise their products to millions of Indian shoppers and drive targeted traffic to their stores. In June 2013, we launched http://www.amazon.in">www.amazon.in for shoppers in India. With http://www.amazon.in">www.amazon.in, we endeavor to give customers more of what they want – low prices, vast selection, fast and reliable delivery, and a trusted and convenient online shopping experience. In just over a year of launching our India operations, we have expanded our offering to over 18 million products across 36 departments and 100s of categories! Our philosophy of working backwards from the customers is what drives our growth and success.

We will continue to strive to become a trusted and meaningful sales and logistics channel for retailers of all sizes across India and a fast, reliable and convenient online shopping destination for consumers. For us, it is always “Day 1” and we are committed to aggressively invest over the long-term and relentlessly focus on raising the bar for customer experience in India. Amazon India offers opportunities where you can dive right in, work with smart people on challenging problems and make an impact that contributes to the lives of millions. Join us so you can - Work Hard, Have Fun and Make History.

 

Basic Qualifications:

 

3+ years’ experience building successful production software systems
A solid grounding in Computer Science fundamentals (based on a BS or MS in CS or related field)
The ability to take convert raw requirements into good design while exploring technical feasibility tradeoffs
Expertise in System design (design patterns, LLD, HLD, Solid principle, OOAD, Distributed systems etc..), Architecture (MVC/Micro services).
Good understanding of at least some of the modern programming languages (Java) and open-source technologies (C++, Python, Scala, C#, PHP, Ruby etc..)
Excellence in technical communication
Has experience in mentoring other software developers
 

Preferred Qualifications:

 

BS/MS in Computer Science or equivalent
Experience developing service oriented architectures and an understanding of design for scalability, performance and reliability
Demonstrated ability to mentor other software developers to maintain architectural vision and software quality
Demonstrated ability to achieve stretch goals in a highly innovative and fast paced environment
Expertise in delivering high-quality, innovative application
Strong desire to build, sense of ownership, urgency, and drive
Strong organizational and problem solving skills with great attention to detail
Ability to triage issues, react well to changes, work with teams and ability to multi-task on multiple products and projects.
Experience building highly scalable, high availability services
The ideal candidate will be a visionary leader, builder and operator.
He/she should have experience leading or contributing to multiple simultaneous product development efforts and initiatives.
He/she needs to balance technical leadership with strong business judgment to make the right decisions about technology choices.
He/she needs to be constantly striving for simplicity, and at the same time demonstrate significant creativity, innovation and judgment
Proficiency in, at least, one modern programming language.
Experience in SQL or Non-SQL database.
Strong sense of ownership, urgency, and drive.
Demonstrated leadership abilities in an engineering environment in driving operational excellence and best practices.
Demonstrated ability to achieve stretch goals in a highly innovative and fast paced environment.
Excellent communication, collaboration, reporting, analytical and problem solving skills.
 

 

Good to Have:

Knowledge of professional software engineering practices for the full software development life cycle, including coding standards, code reviews, source control management, build processes, testing, and operations
Experience with enterprise-wide systems
Experience influencing software engineers best practices within your team
Hands-on expertise in many disparate technologies, typically ranging from front-end user interfaces through to back-end systems and all points in between
Strong written and verbal communication skills preferred
 

Key Points to remember:

 

Strong knowledge of the Software Development Life Cycle methodology
Technical design, development and implementation decisions on the use of technology in area(s) of specialization.
Write or modify programming code to suit customer's needs.
Unit test to assure meets requirements, including integration test as needed.
Ability to understand and analyze issues and uses judgment to make decisions.
Strong problem solving & troubleshooting skills
Strong communication skills
Responsible for self-development according to professional development plan
 

"""
class JobD(BaseModel):
    role:str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience: float | None
    education_requirements: list[str]
    responsibilities: list[str]
    
jobd_schema = JobD.model_json_schema()

system_prompt = f""" You are an expert HR assistant. 
Your job is to analyze job descriptions and extract structured information from them.
Return ONLY valid JSON matching this schema:
{jobd_schema}
IMPORTANT:
Do Not return the schema itself, only return the JSON data.
Do NOT return fields like "properties" or "type" or "title" in your response.
Fill the schema fields with the relevant information extracted from the job description.
If minimum experience is not mentioned, return null for that field.
If information for a lsit is missing, return an empty list for that field.
Do not invent information """

user_propmt = f""" Analyze the following job description and extract the relevant information in JSON format according to the schema provided: {job_description}"""


message_system = {"role": "system", "content": system_prompt}

message_user = {"role": "user", "content": user_propmt}

response_format = {
    "type": "json_object"
}

messages = [message_system, message_user]
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format, temperature=0)

answer = response.choices[0].message.content
raw_json = answer


import json
job_data = json.loads(raw_json)
job = JobD(**job_data)
print(job.minimum_experience)
print(job.education_requirements)



#parse real
class MatchResult(BaseModel):
    candidate_name: str | None = None
    score: float
    matching_skills: list[str] = []
    matching_important_skills: list[str] = []
    missing_skills: list[str] = []
    experience_requirement_met: bool | None = None
    verdict: str = ""
    reasoning: str = ""
class Experience(BaseModel):
    company: str | None = None
    role: str | None = None
    duration: str | None = None
    description: str | None = None
    skills_used : list[str] = []
    
class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    
    total_experience_years: float | None = None
    
    skills: list[str] = []
    experience: list[Experience] = []
    education: list[str] = []
    projects: list[str] = []
    certifications: list[str] = []
    
resume_schema = Resume.model_json_schema()
def final_score(job,resume):
    match_schema = MatchResult.model_json_schema()
    prompt = f""" You are an expert HR assistant.
    Compare the job description and the resume and return a JSON object with the following schema:
    JOB DESCRIPTION: {job.model_dump_json(indent=2)}
    CANDIDATE RESUME: {resume.model_dump_json(indent=2)}
    Return JSON matching the schema: {match_schema}
    
       Fill every field in the schema:
    1. candidate_name
    2. matching_skills
    3. matching_important_skills (the job's required skills that the candidate has)
    4. missing_skills (required skills the candidate lacks)
    5. experience_requirement_met (true or false)
    6. score: overall match from 0 to 100
    7. verdict: one short sentence
    8. reasoning: 2-3 sentences explaining why this score was given
    
    
    keep the JSON response concise and do not include any extra information. Do not include any text outside of the JSON object. 
    """
    message = {
        "role": "user", "content": prompt
    }
    messages = [message_system, message]
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format, temperature=0)
    data = json.loads(response.choices[0].message.content)
    return MatchResult(**data)

def parse_resume(resume_text):
    system_prompt = f""" You are an expert resume parser.
    Your job is to analyze resumes and extract structured information from them.
    Return ONLY valid JSON matching this schema:
    {resume_schema}
    IMPORTANT:
    Do Not return the schema itself, only return the JSON data.
    Fill the schema fields with the relevant information extracted from the resume.
    If information for a list is missing, return an empty list for that field.
    """
    
    user_propmt = f""" Analyze the following resume and extract the relevant information in JSON format according to the schema provided: {resume_text}"""
    
    message_system = {"role": "system", "content": system_prompt}
    message_user = {"role": "user", "content": user_propmt}
    messages = [message_system, message_user]
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format, temperature=0)
    answer = response.choices[0].message.content
    raw_json = answer
    data = json.loads(raw_json)
    resume = Resume(**data)
    return resume


from pypdf import PdfReader
from docx import Document
def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def read_docx(file_path):
    document = Document(file_path)
    text=""
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text += paragraph.text + "\n"
            
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text += cell.text + "\n"
                    
    return text

def read_resume(file_path):
    if file_path.suffix.lower() == ".pdf":
        return read_pdf(file_path)
    elif file_path.suffix.lower() == ".docx":   
        return read_docx(file_path)
    else:
        return None
    
    
    
    
resume_folder = Path(__file__).resolve().parent / "resumes"
all_results = []
for file_path in resume_folder.iterdir():
    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        continue
    print("\nProcessing:", file_path.name)
    resume_text = read_resume(file_path)
    parsed_resume = parse_resume(resume_text)
    time.sleep(5)
    result = final_score(job, parsed_resume)
    time.sleep(5)
    print("Score:", result.score)
    print("Verdict:", result.verdict)
    print("Why:", result.reasoning)
    print("Matching skills:", ", ".join(result.matching_skills) or "none")
    print("Missing skills:", ", ".join(result.missing_skills) or "none")
    print("Experience requirement met:", result.experience_requirement_met)
    all_results.append({"file": file_path.name, **result.model_dump()})

all_results.sort(
    key=lambda candidate: candidate["score"], reverse=True
)
top_2 = all_results[:2]
worst_2 = all_results[-2:]

def show(candidate):
    print(f"\nFile: {candidate['file']}")
    print(f"Score: {candidate['score']:.1f}")
    print(f"Verdict: {candidate['verdict']}")
    print(f"Why: {candidate['reasoning']}")
    print(f"Missing: {', '.join(candidate['missing_skills']) or 'none'}")


print("\n=== Top 2 Candidates ===")
for candidate in top_2:
    show(candidate)

print("\n=== Worst 2 Candidates ===")
for candidate in worst_2:
    show(candidate)
    
    
import json
with open(Path(__file__).resolve().parent / "results.json", "w") as f:
    json.dump(all_results, f, indent=2)