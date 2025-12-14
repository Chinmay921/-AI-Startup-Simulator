"""Investor Agent - Critically evaluates the startup."""
from typing import Dict, Any
import sys
from pathlib import Path

# Ensure project root is in path
project_root = Path(__file__).parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.utils.llm import LLMClient


class InvestorAgent:
    """Investor Agent that critically evaluates the startup and asks tough questions."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client
    
    def evaluate_startup(
        self,
        startup_proposal: Dict[str, Any],
        technical_design: Dict[str, Any],
        market_analysis: Dict[str, Any],
        roadmap: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Critically evaluate the startup as an investor would.
        
        Args:
            startup_proposal: CEO's startup proposal
            technical_design: CTO's technical evaluation
            market_analysis: Marketing agent's market analysis
            roadmap: Product roadmap
            
        Returns:
            Investor evaluation with tough questions and feedback
        """
        system_prompt = """You are a seasoned venture capitalist who has seen hundreds of pitches.
You ask tough questions and identify weaknesses. You're not mean, but you're direct and honest.
You care about: market size, defensibility (moat), traction, team, and execution risk.
You provide constructive feedback that helps founders think more clearly."""

        prompt = f"""Evaluate this startup as if you're in a pitch meeting. Be critical but constructive.

STARTUP PROPOSAL:
{self._format_dict(startup_proposal)}

TECHNICAL DESIGN:
{self._format_dict(technical_design)}

MARKET ANALYSIS:
{self._format_dict(market_analysis)}

PRODUCT ROADMAP:
{self._format_dict(roadmap)}

As an investor, evaluate:

1. Market Opportunity: Is the market big enough? Is it real?
2. Problem-Solution Fit: Does the solution really solve the problem?
3. Moat/Defensibility: What prevents competitors from copying this?
4. Traction: What evidence is there that people want this?
5. Risks: What are the biggest risks?
6. Questions: What tough questions would you ask?
7. Overall Assessment: Would you invest? Why or why not?
8. Suggestions: What would make this more investable?

Be honest and direct. This is helpful feedback, not just criticism.

Respond in JSON format:
{{
    "market_assessment": "Assessment of market opportunity",
    "problem_solution_fit": "Does solution solve the problem?",
    "moat": "What is the defensible moat? Is it strong enough?",
    "traction_concerns": "What traction exists? What's missing?",
    "risks": ["Risk 1", "Risk 2", ...],
    "tough_questions": [
        "Question 1",
        "Question 2",
        ...
    ],
    "investment_decision": "Would invest / Would not invest / Maybe",
    "investment_reasoning": "Why or why not",
    "suggestions": [
        "Suggestion 1",
        "Suggestion 2",
        ...
    ]
}}"""

        response = self.llm.generate_json(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.6
        )
        
        return response
    
    def _format_dict(self, data: Dict[str, Any]) -> str:
        """Format a dictionary for display in prompts."""
        if not data:
            return "None"
        
        lines = []
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"{key}:")
                for sub_key, sub_value in value.items():
                    lines.append(f"  {sub_key}: {sub_value}")
            elif isinstance(value, list):
                lines.append(f"{key}:")
                for item in value:
                    if isinstance(item, dict):
                        for sub_key, sub_value in item.items():
                            lines.append(f"  {sub_key}: {sub_value}")
                    else:
                        lines.append(f"  - {item}")
            else:
                lines.append(f"{key}: {value}")
        
        return "\n".join(lines)

