"""Orchestrator that manages the multi-agent workflow."""
from typing import Dict, Any
import json
import sys
from pathlib import Path

# Ensure project root is in path for absolute imports
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.utils.llm import LLMClient
from src.agents.ceo import CEOAgent
from src.agents.cto import CTOAgent
from src.agents.marketing import MarketingAgent
from src.agents.investor import InvestorAgent
from src.agents.ceo_revise import CEOReviseAgent
from src.utils.render import render_template, save_output


class StartupSimulatorOrchestrator:
    """Orchestrates the multi-agent startup simulation workflow."""
    
    def __init__(self):
        self.llm_client = LLMClient()
        self.ceo = CEOAgent(self.llm_client)
        self.cto = CTOAgent(self.llm_client)
        self.marketing = MarketingAgent(self.llm_client)
        self.investor = InvestorAgent(self.llm_client)
        self.ceo_revise = CEOReviseAgent(self.llm_client)
        
        self.results = {}
    
    def run(self):
        """Execute the full simulation workflow."""
        print("🚀 Starting AI Startup Simulator...\n")
        
        # Step 1: CEO proposes startup
        print("📋 Step 1: CEO proposing startup idea...")
        startup_proposal = self.ceo.propose_startup()
        self.results['startup_proposal'] = startup_proposal
        print(f"✅ CEO proposed: {startup_proposal.get('startup_name', 'Unnamed Startup')}\n")
        
        # Step 2: CTO evaluates and designs
        print("💻 Step 2: CTO evaluating feasibility and designing architecture...")
        technical_design = self.cto.evaluate_and_design(startup_proposal)
        self.results['technical_design'] = technical_design
        print("✅ CTO completed technical evaluation\n")
        
        # Step 3: Marketing analyzes market
        print("📊 Step 3: Marketing agent analyzing market and building GTM strategy...")
        market_analysis = self.marketing.analyze_market(startup_proposal)
        self.results['market_analysis'] = market_analysis
        print("✅ Marketing completed market analysis\n")
        
        # Step 4: CTO creates roadmap
        print("🗺️  Step 4: CTO creating product roadmap...")
        roadmap = self.cto.create_roadmap(startup_proposal, technical_design)
        self.results['roadmap'] = roadmap
        print("✅ CTO completed roadmap\n")
        
        # Step 5: Investor evaluates
        print("💰 Step 5: Investor evaluating startup...")
        investor_feedback = self.investor.evaluate_startup(
            startup_proposal,
            technical_design,
            market_analysis,
            roadmap
        )
        self.results['investor_feedback'] = investor_feedback
        print("✅ Investor completed evaluation\n")
        
        # Step 6: CEO refines strategy
        print("🔄 Step 6: CEO refining strategy based on feedback...")
        refined_strategy = self.ceo_revise.refine_strategy(
            startup_proposal,
            technical_design,
            market_analysis,
            investor_feedback
        )
        self.results['refined_strategy'] = refined_strategy
        print("✅ CEO completed strategy refinement\n")
        
        # Generate outputs
        print("📝 Generating output documents...")
        self._generate_outputs()
        print("✅ All outputs generated!\n")
        
        return self.results
    
    def _generate_outputs(self):
        """Generate all output documents from templates."""
        # Prepare context for templates
        context = {
            'startup_name': self.results['startup_proposal'].get('startup_name', 'Unnamed Startup'),
            'proposal': self.results['startup_proposal'],
            'technical_design': self.results['technical_design'],
            'market_analysis': self.results['market_analysis'],
            'roadmap': self.results['roadmap'],
            'investor_feedback': self.results['investor_feedback'],
            'refined_strategy': self.results['refined_strategy']
        }
        
        # Generate pitch deck
        pitch_deck = render_template('pitch_deck.md.j2', context)
        save_output('pitch_deck.md', pitch_deck)
        print("  ✓ Generated pitch_deck.md")
        
        # Generate roadmap
        roadmap_doc = render_template('roadmap.md.j2', context)
        save_output('roadmap.md', roadmap_doc)
        print("  ✓ Generated roadmap.md")
        
        # Generate market analysis
        market_doc = render_template('market_analysis.md.j2', context)
        save_output('market_analysis.md', market_doc)
        print("  ✓ Generated market_analysis.md")
        
        # Save raw JSON results
        json_output = json.dumps(self.results, indent=2, ensure_ascii=False)
        save_output('results.json', json_output)
        print("  ✓ Generated results.json")
    
    def get_results(self) -> Dict[str, Any]:
        """Get the simulation results."""
        return self.results

