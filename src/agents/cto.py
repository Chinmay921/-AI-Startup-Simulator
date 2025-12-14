"""CTO Agent - Designs system architecture and evaluates technical feasibility."""
from typing import Dict, Any
import sys
from pathlib import Path

# Ensure project root is in path
project_root = Path(__file__).parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.utils.llm import LLMClient


class CTOAgent:
    """CTO Agent that designs architecture and evaluates technical feasibility."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client
    
    def evaluate_and_design(
        self,
        startup_proposal: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Evaluate technical feasibility and propose architecture.
        
        Args:
            startup_proposal: CEO's startup proposal
            
        Returns:
            Technical evaluation and architecture proposal
        """
        system_prompt = """You are a pragmatic CTO with experience building scalable systems.
You think about technical tradeoffs, feasibility, and long-term maintainability.
You explain technical concepts in simple terms that business people can understand.
You're honest about what's feasible and what's not."""

        prompt = f"""Evaluate this startup proposal and design a technical architecture:

STARTUP PROPOSAL:
Problem: {startup_proposal.get('problem', 'N/A')}
Solution: {startup_proposal.get('solution', 'N/A')}
Target Customer: {startup_proposal.get('target_customer', 'N/A')}

Your task:
1. Evaluate technical feasibility (is this buildable?)
2. Propose a system architecture
3. Identify technical risks and challenges
4. Suggest a tech stack (be specific but practical)
5. Explain how AI/ML fits into the solution (if applicable)
6. Estimate MVP complexity (simple/medium/complex)

Respond in JSON format:
{{
    "feasibility": "Assessment of whether this is technically feasible",
    "architecture_overview": "High-level system architecture description",
    "tech_stack": {{
        "frontend": "Frontend technology",
        "backend": "Backend technology",
        "database": "Database technology",
        "ai_ml": "AI/ML tools and frameworks",
        "infrastructure": "Hosting/infrastructure approach"
    }},
    "technical_risks": ["Risk 1", "Risk 2", ...],
    "mvp_complexity": "simple/medium/complex",
    "scalability_considerations": "How to scale this system",
    "ai_integration": "How AI/ML is used in the solution"
}}"""

        response = self.llm.generate_json(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.6
        )
        
        return response
    
    def create_roadmap(
        self,
        startup_proposal: Dict[str, Any],
        technical_design: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Create a product roadmap based on technical design.
        
        Args:
            startup_proposal: CEO's startup proposal
            technical_design: Technical architecture design
            
        Returns:
            Product roadmap with MVP, short-term, and long-term plans
        """
        system_prompt = """You are a CTO creating a realistic product roadmap.
You understand that MVPs should be minimal but valuable. You plan for iterative development."""

        prompt = f"""Create a product roadmap for this startup:

STARTUP: {startup_proposal.get('startup_name', 'N/A')}
SOLUTION: {startup_proposal.get('solution', 'N/A')}
MVP COMPLEXITY: {technical_design.get('mvp_complexity', 'medium')}

Create a roadmap with:
1. MVP (Minimum Viable Product) - what can be built in 2-3 months
2. Short-term (3-6 months) - features to add after MVP
3. Long-term (12+ months) - vision for the product

Be specific about features, not just vague descriptions.

Respond in JSON format:
{{
    "mvp": {{
        "timeline": "2-3 months",
        "features": ["Feature 1", "Feature 2", ...],
        "success_metrics": "How to measure MVP success"
    }},
    "short_term": {{
        "timeline": "3-6 months",
        "features": ["Feature 1", "Feature 2", ...],
        "goals": "What this phase achieves"
    }},
    "long_term": {{
        "timeline": "12+ months",
        "vision": "Long-term product vision",
        "features": ["Feature 1", "Feature 2", ...]
    }}
}}"""

        response = self.llm.generate_json(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.7
        )
        
        return response

