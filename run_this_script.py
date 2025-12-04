from linkedin_scraper import scrape_linkedin_jobs
import pandas as pd

search_keywords = (
    # ----------------------------
    # Software Engineering
    # ----------------------------
    "software engineer", "software developer", "backend developer",
    "frontend developer", "full stack developer", "react developer",
    "angular developer", "nodejs developer", "python developer",
    "java developer", ".net developer", "mobile developer",
    "flutter developer", "ios developer", "android developer",
    "rust developer", "go developer",

    # ----------------------------
    # QA & Testing
    # ----------------------------
    "software tester", "qa engineer", "qa analyst", "manual tester",
    "automation tester", "test automation engineer",
    "selenium tester", "api tester", "mobile automation tester",
    "performance tester", "load tester", "qa automation engineer",
    "test analyst", "qa lead", "test lead",

    # ----------------------------
    # Data Engineering
    # ----------------------------
    "data engineer", "etl engineer", "etl developer",
    "big data engineer", "spark engineer", "hadoop engineer",
    "azure data engineer", "aws data engineer", "gcp data engineer",
    "pipeline engineer", "data warehouse engineer",

    # ----------------------------
    # Data Analysis & BI
    # ----------------------------
    "data analyst", "business analyst", "bi analyst",
    "power bi analyst", "tableau analyst", "reporting analyst",
    "data visualization specialist",

    # ----------------------------
    # Data Science
    # ----------------------------
    "data scientist", "machine learning engineer",
    "deep learning engineer", "ml engineer", "nlp engineer",
    "statistical modeler", "quantitative analyst",

    # ----------------------------
    # AI, LLMs & Generative AI
    # ----------------------------
    "ai engineer", "ai specialist", "ai researcher",
    "ai consultant", "generative ai engineer", "llm engineer",
    "rag engineer", "rag developer", "ai product manager",
    "reinforcement learning engineer", "mlops engineer",
    "llmops engineer", "ai trainer",

    # ----------------------------
    # Cybersecurity
    # ----------------------------
    "cyber security", "cyber security analyst", "soc analyst",
    "security engineer", "penetration tester",
    "ethical hacker", "security operations", "incident responder",
    "dfir analyst", "threat hunter", "vulnerability analyst",
    "oscp tester", "red team engineer", "blue team analyst",

    # ----------------------------
    # Cloud & DevOps
    # ----------------------------
    "devops engineer", "cloud engineer", "aws engineer",
    "azure engineer", "gcp engineer", "kubernetes engineer",
    "docker engineer", "sre engineer", "platform engineer",

    # ----------------------------
    # Product Roles
    # ----------------------------
    "product manager", "technical product manager",
    "product owner", "scrum master", "solutions architect",
    "enterprise architect",

    # ----------------------------
    # Embedded & IoT & Robotics
    # ----------------------------
    "embedded engineer", "iot engineer", "firmware engineer",
    "robotics engineer", "automation control engineer",
    "autonomous systems engineer"
    )

fulldf = pd.DataFrame()

for keyword in search_keywords:

    print(keyword)
    df = scrape_linkedin_jobs(keyword, "Egypt", target_jobs=5) # target jobs -> number of jobs PER title
    fulldf = pd.concat([fulldf, df], ignore_index=True)

fulldf = fulldf.drop_duplicates(subset=['job_link'], keep='first')
fulldf.to_csv("result.csv")