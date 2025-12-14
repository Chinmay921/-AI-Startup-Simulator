"""Main entry point for the AI Startup Simulator."""
import sys
from pathlib import Path

# Add parent directory to path so we can import src as a package
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.orchestrator import StartupSimulatorOrchestrator


def main():
    """Run the AI Startup Simulator."""
    print("=" * 60)
    print("AI STARTUP SIMULATOR")
    print("=" * 60)
    print()
    
    try:
        orchestrator = StartupSimulatorOrchestrator()
        results = orchestrator.run()
        
        print("=" * 60)
        print("SIMULATION COMPLETE!")
        print("=" * 60)
        print()
        print("📁 Output files saved to: outputs/")
        print("  - pitch_deck.md")
        print("  - roadmap.md")
        print("  - market_analysis.md")
        print("  - results.json")
        print()
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Check that .env file exists with LLM_API_KEY, LLM_BASE_URL, and LLM_MODEL")
        print("2. Verify your LLM API is accessible")
        print("3. Check that all dependencies are installed: pip install -r requirements.txt")
        sys.exit(1)


if __name__ == "__main__":
    main()

