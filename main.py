from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 1. CORS Setup (Essential for Agent.ai to talk to this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Input Data Model
class RoleRequest(BaseModel):
    role: str

# 3. The Knowledge Base (The "Brain")
DATA = {
    "ceo": {
        "pain": "EBITDA optimization, operational runway, investor relations",
        "hook": "saw your latest quarterly growth metrics"
    },
    "cto": {
        "pain": "technical debt reduction, SOC2/ISO compliance, developer velocity",
        "hook": "noticed your team is scaling engineering headcount"
    },
    "cmo": {
        "pain": "CAC reduction, multi-touch attribution, brand differentiation",
        "hook": "analyzed your current ad spend efficiency"
    },
    "vp sales": {
        "pain": "pipeline velocity, quota attainment, reducing ramp time",
        "hook": "saw you are expanding your SDR team"
    },
    "marketing": {
        "pain": "lead quality, content ROI, marketing automation",
        "hook": "loved your recent campaign on LinkedIn"
    },
    "hr": {
        "pain": "talent retention, employer branding, remote culture",
        "hook": "noticed your open roles across multiple geographies"
    },
    "founder": {
        "pain": "product-market fit, fundraising, hiring core team",
        "hook": "congrats on the recent launch"
    }
}

# 4. The API Endpoint
@app.post("/enrich")
async def enrich_profile(request: RoleRequest):
    role_key = request.role.lower()
    
    # Logic: Search for role in our database
    result = DATA.get(role_key)
    
    # Fuzzy match (e.g. if they typed "Marketing Manager", match "marketing")
    if not result:
        for key, value in DATA.items():
            if key in role_key:
                result = value
                break
    
    # Fallback (Safety Net)
    if not result:
        result = {
            "pain": "operational efficiency and strategic growth",
            "hook": "I've been following your company's trajectory"
        }

    return {
        "role": request.role,
        "pain_points": result["pain"],
        "suggested_hook": result["hook"]
    }