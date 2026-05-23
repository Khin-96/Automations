import json
import time
from typing import List, Dict, Any
from sales_crew import Agent, Task, Crew

class RecruitingCrew:
    def __init__(self, data_path: str):
        self.data_path = data_path
        self.job_desc = {}
        self.candidates = []
        self.load_data()

    def load_data(self):
        """Loads job descriptions and candidate list from config json."""
        try:
            with open(self.data_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.job_desc = data.get("job_description", {})
                self.candidates = data.get("candidates", [])
        except FileNotFoundError:
            self.job_desc = {}
            self.candidates = []

    def score_candidate(self, candidate: Dict[str, Any]) -> Dict[str, Any]:
        """Calculates algorithmic compliance score comparing candidate metrics to role requirements."""
        reqs = self.job_desc.get("requirements", [])
        cand_skills = [s.lower() for s in candidate.get("skills", [])]
        cand_exp = candidate.get("experience", "").lower()
        
        # 1. Experience score (out of 30)
        exp_score = 15 # baseline
        if "6 years" in cand_exp or "senior" in cand_exp:
            exp_score = 30
        elif "5 years" in cand_exp:
            exp_score = 27
        elif "3 years" in cand_exp:
            exp_score = 18

        # 2. Skill compliance score (out of 40)
        skills_matched = []
        req_keywords = {
            "python": ["python"],
            "langchain": ["langchain", "llamaindex", "langgraph"],
            "vector": ["pinecone", "milvus", "qdrant", "vector"],
            "containerization": ["docker", "kubernetes", "fargate", "containerize"],
            "aws": ["aws", "s3", "ecs", "fargate"]
        }
        
        for req_key, aliases in req_keywords.items():
            for alias in aliases:
                if alias in cand_skills or alias in cand_exp:
                    skills_matched.append(req_key)
                    break
                    
        skill_score = (len(skills_matched) / len(req_keywords)) * 40

        # 3. Leadership & agentic workflow score (out of 30)
        pref_score = 10 # baseline
        if "led" in cand_exp or "leadership" in cand_exp or "architected" in cand_exp:
            pref_score += 10
        if "crewai" in cand_skills or "autogen" in cand_exp or "agentic" in cand_exp:
            pref_score += 10

        total_score = exp_score + skill_score + pref_score
        
        return {
            "name": candidate["name"],
            "total_score": round(total_score, 1),
            "experience_score": f"{exp_score}/30",
            "skills_score": f"{round(skill_score, 1)}/40",
            "preferred_score": f"{pref_score}/30",
            "matched_requirements": list(set(skills_matched)),
            "missing_requirements": [k for k in req_keywords.keys() if k not in skills_matched]
        }

    def generate_interview_questions(self, score_report: Dict[str, Any], candidate: Dict[str, Any]) -> str:
        """Drafts custom technical and behavioral interview questions targeted at candidate experience gaps."""
        name = candidate["name"]
        missing = score_report["missing_requirements"]
        exp = candidate["experience"]
        
        questions = [
            f"Candidate Summary Profile: {name}",
            f"Assigned Compliance Rating: {score_report['total_score']}%",
            f"Identified Skills Gaps to Probe: {', '.join(missing) if missing else 'None detected'}",
            "\nBehavioral Questions:",
            f" 1. Your resume highlights that you spent extensive time at your previous role as a systems/AI developer. Can you describe a specific time you had to guide a technical cross-functional team through a major platform migration?"
        ]
        
        # Target questions to gaps
        if "langchain" in missing or "vector" in missing:
            questions.append(" 2. The Lead AI Architect role heavily relies on advanced LLM pipeline design. Can you contrast the data retrieval trade-offs between dense semantic vector databases (like Pinecone/Milvus) versus traditional indexing methodologies?")
        else:
            questions.append(" 2. You have extensive experience with advanced orchestration tools like LangChain and CrewAI. Can you explain how you handle state management, multi-agent feedback loops, and query rewriting in production systems?")
            
        if "containerization" in missing or "aws" in missing:
            questions.append(" 3. Production reliability is a core element. How would you design and automate a high-availability cloud architecture if standard container endpoints (Docker/ECS) are not available?")
        else:
            questions.append(" 3. Since you worked closely with ECS, Docker, and AWS deployment infrastructures, how do you handle rate-limiting limits, API fallbacks, and cost structures when running large-scale multi-agent campaigns in parallel?")

        return "\n".join(questions)

    def run_recruiting_pipeline(self) -> List[Dict[str, Any]]:
        """Executes candidate matching, scores all candidates, ranks them, and builds custom question banks."""
        ranked_results = []
        for cand in self.candidates:
            score = self.score_candidate(cand)
            questions = self.generate_interview_questions(score, cand)
            ranked_results.append({
                "candidate": cand,
                "evaluation": score,
                "interview_script": questions
            })
            
        # Rank by total score descending
        ranked_results.sort(key=lambda x: x["evaluation"]["total_score"], reverse=True)
        return ranked_results
