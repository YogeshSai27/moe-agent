# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()

# # 1. CORS Setup (Essential for Agent.ai to talk to this API)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # 2. Input Data Model
# class RoleRequest(BaseModel):
#     role: str

# # 3. The Knowledge Base (The "Brain")
# DATA = {
#     "ceo": {
#         "pain": "EBITDA optimization, operational runway, investor relations",
#         "hook": "saw your latest quarterly growth metrics"
#     },
#     "cto": {
#         "pain": "technical debt reduction, SOC2/ISO compliance, developer velocity",
#         "hook": "noticed your team is scaling engineering headcount"
#     },
#     "cmo": {
#         "pain": "CAC reduction, multi-touch attribution, brand differentiation",
#         "hook": "analyzed your current ad spend efficiency"
#     },
#     "vp sales": {
#         "pain": "pipeline velocity, quota attainment, reducing ramp time",
#         "hook": "saw you are expanding your SDR team"
#     },
#     "marketing": {
#         "pain": "lead quality, content ROI, marketing automation",
#         "hook": "loved your recent campaign on LinkedIn"
#     },
#     "hr": {
#         "pain": "talent retention, employer branding, remote culture",
#         "hook": "noticed your open roles across multiple geographies"
#     },
#     "founder": {
#         "pain": "product-market fit, fundraising, hiring core team",
#         "hook": "congrats on the recent launch"
#     }
# }

# # 4. The API Endpoint
# @app.post("/enrich")
# async def enrich_profile(request: RoleRequest):
#     role_key = request.role.lower()
    
#     # Logic: Search for role in our database
#     result = DATA.get(role_key)
    
#     # Fuzzy match (e.g. if they typed "Marketing Manager", match "marketing")
#     if not result:
#         for key, value in DATA.items():
#             if key in role_key:
#                 result = value
#                 break
    
#     # Fallback (Safety Net)
#     if not result:
#         result = {
#             "pain": "operational efficiency and strategic growth",
#             "hook": "I've been following your company's trajectory"
#         }

#     return {
#         "role": request.role,
#         "pain_points": result["pain"],
#         "suggested_hook": result["hook"]

#     }


#test version 
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS so Agent.ai can talk to us
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class RoleRequest(BaseModel):
    role: str

# 1. THE EXPERT KNOWLEDGE BASE (High-IQ Business Logic)
KNOWLEDGE_BASE = {
    "executive": {
        "pain": "EBITDA optimization, operational runway, investor relations",
        "hook": "saw your latest quarterly growth metrics"
    },
    "tech": {
        "pain": "technical debt reduction, SOC2/ISO compliance, developer velocity",
        "hook": "noticed your team is scaling engineering headcount"
    },
    "marketing": {
        "pain": "CAC reduction, multi-touch attribution, brand differentiation",
        "hook": "analyzed your current ad spend efficiency"
    },
    "sales": {
        "pain": "pipeline velocity, quota attainment, reducing ramp time",
        "hook": "saw you are expanding your SDR team"
    },
    "product": {
        "pain": "feature adoption, user churn, roadmap alignment",
        "hook": "saw your recent feature rollout"
    },
    "hr": {
        "pain": "talent retention, employer branding, remote culture",
        "hook": "noticed your open roles across multiple geographies"
    }
}

# 2. THE SMART MAPPING ENGINE (The Upgrade)
# This maps synonyms to the main categories.
ROLE_MAP = {
    "tech": ["cto", "engineering", "developer", "architect", "security", "ciso", "tech", "data", "it manager", "backend", "frontend"],
    "marketing": ["cmo", "marketing", "brand", "growth", "content", "seo", "demand", "social"],
    "sales": ["vp sales", "cro", "account", "sdr", "business dev", "revenue", "sales", "ae"],
    "product": ["product", "pm", "head of product", "cpo", "ux", "design"],
    "hr": ["hr", "people", "talent", "recruiter", "culture", "learning"],
    "executive": ["ceo", "founder", "president", "owner", "director", "manager", "lead", "chairman"]
}

@app.post("/enrich")
async def enrich_profile(request: RoleRequest):
    user_role = request.role.lower()
    
    # 3. INTELLIGENT MATCHING LOGIC
    found_category = None
    
    # Check if the role matches any keyword in our map
    for category, keywords in ROLE_MAP.items():
        if any(keyword in user_role for keyword in keywords):
            found_category = category
            break
            
    # 4. RETRIEVE DATA
    if found_category:
        data = KNOWLEDGE_BASE[found_category]
        # We return the CATEGORY name so the user knows we understood them
        response_pain = data["pain"]
        response_hook = data["hook"]
    else:
        # Fallback for completely unknown roles (e.g. "Dentist")
        response_pain = "operational efficiency and strategic growth"
        response_hook = "I've been following your company's trajectory"

    return {
        "role": request.role,
        "pain_points": response_pain,
        "suggested_hook": response_hook
    }
