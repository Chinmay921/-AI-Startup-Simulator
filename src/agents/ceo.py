"""CEO Agent - Defines startup vision and initial idea."""
from typing import Dict, Any
import sys
from pathlib import Path

# Ensure project root is in path
project_root = Path(__file__).parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.utils.llm import LLMClient


class CEOAgent:
    """CEO Agent that defines the startup vision and core value proposition."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client
    
    def propose_startup(self) -> Dict[str, Any]:
        """
        Propose a startup idea with problem, solution, and target customer.
        
        Returns:
            Dictionary containing startup proposal
        """
        system_prompt = """You are a visionary CEO with a track record of building successful startups.
You think deeply about real problems that affect real people. You avoid buzzwords and focus on
clear value propositions. You understand that the best startups solve problems people are willing
to pay for, not just nice-to-have features."""

        prompt = """Propose a startup idea. Think of a real problem that affects a specific group of people,
and propose a solution that leverages AI in a meaningful way (not just for the sake of using AI).

Your proposal should include:
1. Problem: A clear, specific problem that real people face
2. Solution: How your product/service solves this problem
3. Target Customer: Who specifically will use and pay for this
4. Core Value Proposition: Why this matters and why now
5. Startup Name: A memorable name for the startup

Respond in JSON format with the following structure:
{
    "problem": "Clear description of the problem",
    "solution": "How the solution addresses the problem",
    "target_customer": "Specific description of target users",
    "value_proposition": "Why this matters and why now",
    "startup_name": "Name of the startup"
}"""

        response = self.llm.generate_json(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.8
        )
        
        return response
    
    def refine_strategy(
        self,
        initial_proposal: Dict[str, Any],
        cto_feedback: Dict[str, Any],
        marketing_analysis: Dict[str, Any],
        investor_feedback: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Refine the startup strategy based on feedback from other agents.
        
        Args:
            initial_proposal: Original startup proposal
            cto_feedback: Technical feedback from CTO
            marketing_analysis: Market analysis from Marketing agent
            investor_feedback: Critical feedback from Investor
            
        Returns:
            Refined strategy
        """
        system_prompt = """You are a CEO who listens to feedback and makes strategic decisions.
You balance vision with pragmatism. You know when to pivot and when to stay the course.
You synthesize feedback from technical, market, and investor perspectives to create a stronger strategy."""

        prompt = f"""Based on the following feedback, refine the startup strategy:

INITIAL PROPOSAL:
{self._format_dict(initial_proposal)}

CTO FEEDBACK:
{self._format_dict(cto_feedback)}

MARKETING ANALYSIS:
{self._format_dict(marketing_analysis)}

INVESTOR FEEDBACK:
{self._format_dict(investor_feedback)}

Refine the strategy by:
1. Addressing valid concerns raised
2. Strengthening weak points
3. Clarifying the value proposition
4. Adjusting the approach if needed (but keep the core vision)

Respond in JSON format:
{{
    "refined_problem": "Updated problem statement",
    "refined_solution": "Updated solution description",
    "refined_target_customer": "Updated target customer",
    "refined_value_proposition": "Updated value proposition",
    "key_changes": "What changed and why",
    "vision": "Long-term vision for the startup"
}}"""

        response = self.llm.generate_json(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.7
        )
        
        return response
    
    def _format_dict(self, data: Dict[str, Any]) -> str:
        """Format a dictionary for display in prompts."""
        if not data:
            return "None"
        return "\n".join(f"- {k}: {v}" for k, v in data.items() if v)

