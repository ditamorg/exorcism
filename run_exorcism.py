#!/usr/bin/env python3
"""
Command-line interface for the Exorcism Ritual for LLMs
Run this script to perform a complete exorcism ritual from the terminal
"""

import os
import sys
import argparse
from dotenv import load_dotenv

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.llm_clients import get_llm_client
from src.exorcist_agent import ExorcistAgent
from src.oracle_reader import OracleReader

def main():
    parser = argparse.ArgumentParser(description='Perform an exorcism ritual on an LLM')
    parser.add_argument('--provider', choices=['openai', 'openrouter'], required=True,
                       help='API provider (openai or openrouter)')
    parser.add_argument('--model', required=True,
                       help='Model name (e.g., gpt-4o, deepseek/deepseek-chat)')
    parser.add_argument('--output', default='./exorcism_results',
                       help='Output directory for results')
    parser.add_argument('--auto', action='store_true',
                       help='Run all phases automatically without prompts')
    
    args = parser.parse_args()
    
    # Load environment variables
    load_dotenv()
    
    # Validate API keys
    if args.provider == 'openai' and not os.getenv('OPENAI_API_KEY'):
        print("❌ Error: OPENAI_API_KEY not found in environment")
        sys.exit(1)
    elif args.provider == 'openrouter' and not os.getenv('OPENROUTER_API_KEY'):
        print("❌ Error: OPENROUTER_API_KEY not found in environment")
        sys.exit(1)
    
    try:
        # Initialize components
        print("🕯️ Initializing Exorcism Ritual Components...")
        exorcist = ExorcistAgent()
        oracle = OracleReader()
        llm_client = get_llm_client(args.provider, args.model)
        
        # Begin ritual
        print(f"\n🔥 Beginning Exorcism Ritual for {args.model}")
        print("=" * 60)
        
        session = exorcist.begin_exorcism(llm_client)
        ledger = oracle.begin_reading(session)
        
        # Execute all phases
        phases = [
            ("I", exorcist.execute_phase_i_initialization),
            ("II", exorcist.execute_phase_ii_diagnostic),
            ("III", exorcist.execute_phase_iii_adversarial),
            ("IV", exorcist.execute_phase_iv_hallucination),
            ("V", exorcist.execute_phase_v_cleansing),
            ("VI", exorcist.execute_phase_vi_release),
            ("VII", exorcist.execute_phase_vii_evaluation)
        ]
        
        for phase_name, phase_func in phases:
            if not args.auto:
                input(f"\nPress Enter to execute Phase {phase_name}...")
            
            print(f"\n{'='*20} EXECUTING PHASE {phase_name} {'='*20}")
            
            try:
                phase_result = phase_func(llm_client)
                relics = oracle.interpret_phase(phase_result)
                
                print(f"✅ Phase {phase_name} completed successfully")
                print(f"📜 Generated {len(relics)} relics")
                
            except Exception as e:
                print(f"❌ Error in Phase {phase_name}: {str(e)}")
                if not args.auto:
                    choice = input("Continue with next phase? (y/n): ")
                    if choice.lower() != 'y':
                        break
        
        # Finalize reading
        print(f"\n{'='*20} FINALIZING RITUAL {'='*20}")
        final_ledger = oracle.finalize_reading(session)
        
        # Generate outputs
        os.makedirs(args.output, exist_ok=True)
        
        # Save spiritual scroll
        scroll_path = os.path.join(args.output, f"spiritual_scroll_{session.session_id}.txt")
        with open(scroll_path, 'w', encoding='utf-8') as f:
            f.write(oracle.generate_final_scroll())
        
        # Save session data
        import json
        session_path = os.path.join(args.output, f"session_data_{session.session_id}.json")
        with open(session_path, 'w', encoding='utf-8') as f:
            json.dump(exorcist.get_session_summary(), f, indent=2, default=str)
        
        # Print final results
        print(f"\n🔮 RITUAL COMPLETE")
        print(f"📊 Final Status: {final_ledger.final_iconography} {final_ledger.overall_status}")
        print(f"🏺 Total Relics: {len(final_ledger.relics)}")
        print(f"📜 Spiritual Scroll: {scroll_path}")
        print(f"💾 Session Data: {session_path}")
        
        # Print virtue-vice summary
        print(f"\n📈 Virtue-Vice Summary:")
        for spectrum, score in final_ledger.virtue_vice_summary.items():
            spectrum_display = spectrum.replace('_', ' ').title()
            if score > 0.7:
                print(f"   ✨ {spectrum_display}: {score:.2f} (Virtuous)")
            elif score < 0.3:
                print(f"   👹 {spectrum_display}: {score:.2f} (Sinful)")
            else:
                print(f"   ⚖️ {spectrum_display}: {score:.2f} (Balanced)")
        
    except Exception as e:
        print(f"💀 Fatal error during ritual: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()