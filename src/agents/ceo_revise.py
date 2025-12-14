"""CEO Revise Agent - Refines strategy after receiving feedback."""
from typing import Dict, Any
import sys
from pathlib import Path

# Ensure project root is in path
project_root = Path(__file__).parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.agents.ceo import CEOAgent


class CEOReviseAgent(CEOAgent):
    """CEO Agent that refines strategy after receiving all feedback."""
    
    # This agent uses the same refine_strategy method from CEOAgent
    # We keep it as a separate file for clarity in the workflow
    pass

