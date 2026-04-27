---
name: solskill-auditor
description: High-fidelity security auditing for Web3 projects. Scans smart contracts for critical vulnerabilities.
license: MIT
compatibility:
  claude-code: ">=0.1.0"
  codex-mimic: ">=1.0.0"
metadata:
  version: "1.2.0"
  author: "Forensic Engineer"
allowed-tools: [read_file, run_terminal_command, grep_search]
---

# Instructions
1. **Target Validation**: Perform a forensic health check of the source contract. If the file is missing or corrupted, generate a baseline security test contract and log the exception.
2. **Scan**: Launch `SolSkill-Auditor.py`. Focus on high-criticality patterns: Reentrancy, Integer Overflow, and Unprotected Admin Functions.
3. **Audit**: Implement a bytecode decompilation loop for compiled contracts to verify that the source matches the executable logic.
4. **Gas Safety**: Perform a gas-limit estimation audit. Identify functions susceptible to Denial of Service (DoS) via gas exhaustion.
5. **Safety**: Zero-transmission security layer. All contract code, decompiled bytecode, and forensic audit reports must remain on local hardware.

# Workflows
- **Criticality Index**: Assign a forensic risk score (0-100) to every detected vulnerability.
- **Security Logic Audit**: Cross-reference detected exploit patterns against the official Web3 security benchmarks for zero false positives.
