import os
import re
import logging
import sys
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("audit.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

class SolSkillAuditor:
    """
    A static analysis engine for Solidity smart contracts.
    Detects common vulnerability patterns and logic flaws.
    """
    def __init__(self):
        self.vulnerabilities = {
            "REENTRANCY": {
                "pattern": r"\.call\{value:.*\}\(\"\d*\"\)",
                "severity": "CRITICAL",
                "description": "Potential reentrancy vulnerability via low-level call."
            },
            "TX_ORIGIN": {
                "pattern": r"tx\.origin",
                "severity": "HIGH",
                "description": "Use of tx.origin for authorization; susceptible to phishing."
            },
            "UNPROTECTED_SELFDESTRUCT": {
                "pattern": r"selfdestruct\(",
                "severity": "CRITICAL",
                "description": "Unprotected use of selfdestruct can lead to contract destruction."
            },
            "BLOCK_TIMESTAMP": {
                "pattern": r"block\.timestamp|now",
                "severity": "LOW",
                "description": "Block timestamp can be slightly manipulated by miners."
            }
        }

    def audit_contract(self, file_path):
        """
        Scans a Solidity file for known vulnerability patterns.
        """
        file_path = Path(file_path)
        if not file_path.exists():
            logging.error(f"Audit target not found: {file_path}")
            return None

        logging.info(f"Initiating audit for: {file_path.name}")
        findings = []

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                for i, line in enumerate(lines, 1):
                    for v_type, v_info in self.vulnerabilities.items():
                        if re.search(v_info["pattern"], line):
                            findings.append({
                                "type": v_type,
                                "line": i,
                                "severity": v_info["severity"],
                                "content": line.strip(),
                                "description": v_info["description"]
                            })
        except Exception as e:
            logging.error(f"Failed to read contract file: {e}")
            return None

        return findings

    def generate_report(self, target_name, findings):
        """Displays and logs the audit results."""
        print(f"\n--- Audit Report: {target_name} ---")
        if not findings:
            print("Status: Secure. No major vulnerability patterns detected.")
            logging.info("Audit complete: 0 findings.")
            return

        critical_count = sum(1 for f in findings if f["severity"] == "CRITICAL")
        print(f"Findings detected: {len(findings)} ({critical_count} CRITICAL)")
        
        for f in findings:
            print(f"\n[{f['severity']}] {f['type']} at Line {f['line']}")
            print(f" > {f['content']}")
            print(f" ! {f['description']}")
            logging.warning(f"Finding: {f['severity']} - {f['type']} at line {f['line']}")

def main():
    auditor = SolSkillAuditor()
    target = "test.sol"
    
    # Check if target exists, if not create a placeholder for demo
    if not os.path.exists(target):
        with open(target, 'w') as f:
            f.write("// Sample contract\ncontract Test { function kill() public { selfdestruct(msg.sender); } }")

    findings = auditor.audit_contract(target)
    if findings is not None:
        auditor.generate_report(target, findings)

if __name__ == "__main__":
    main()
