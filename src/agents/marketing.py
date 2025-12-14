"""Marketing Agent - Builds market analysis and GTM strategy."""
from typing import Dict, Any
import sys
from pathlib import Path

# Ensure project root is in path
project_root = Path(__file__).parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.utils.llm import LLMClient


class MarketingAgent:
    """Marketing Agent that builds market analysis and go-to-market strategy."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client
    
    def analyze_market(
        self,
        startup_proposal: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Analyze the market opportunity and build GTM strategy.
        
        Args:
            startup_proposal: CEO's startup proposal
            
        Returns:
            Market analysis including target users, market size, competitors, and GTM strategy
        """
        system_prompt = """You are a marketing expert who understands market dynamics.
You think about real market opportunities, not inflated TAM numbers.
You identify specific customer segments and understand how to reach them.
You're realistic about competition and differentiation."""

        prompt = f"""Analyze the market for this startup:

STARTUP PROPOSAL:
Problem: {startup_proposal.get('problem', 'N/A')}
Solution: {startup_proposal.get('solution', 'N/A')}
Target Customer: {startup_proposal.get('target_customer', 'N/A')}
Value Proposition: {startup_proposal.get('value_proposition', 'N/A')}

Provide a comprehensive market analysis:

1. Target Users: Who specifically will use this? Be specific about demographics, roles, pain points.
2. Ideal Customer Profile (ICP): Detailed description of the ideal customer
3. Market Size: Rough estimates (be realistic, not inflated)
   - Total Addressable Market (TAM)
   - Serviceable Addressable Market (SAM)
   - Serviceable Obtainable Market (SOM)
4. Competitors: Who else solves this problem? How?
5. Differentiation: What makes this startup different?
6. Go-to-Market (GTM) Strategy: How to reach and acquire customers
7. Positioning: How to position this product in the market
8. Messaging: Key messages for different audiences

Respond in JSON format:
{{
    "target_users": "Detailed description of target users",
    "icp": "Ideal Customer Profile description",
    "market_size": {{
        "tam": "Total Addressable Market estimate",
        "sam": "Serviceable Addressable Market estimate",
        "som": "Serviceable Obtainable Market estimate"
    }},
    "competitors": [
        {{
            "name": "Competitor name",
            "approach": "How they solve the problem",
            "strengths": "Their strengths",
            "weaknesses": "Their weaknesses"
        }}
    ],
    "differentiation": "What makes this startup different",
    "gtm_strategy": "Go-to-market strategy",
    "positioning": "How to position the product",
    "messaging": {{
        "primary": "Primary message",
        "for_users": "Message for end users",
        "for_investors": "Message for investors"
    }}
}}"""

        response = self.llm.generate_json(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.7
        )
        
        return response

