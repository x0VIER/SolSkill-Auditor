<p align="center">
  <img src="docs/images/logo.png" width="400" alt="SolSkill Auditor Logo">
</p>

<p align="center">
  <b>SolSkill Auditor</b><br>
  High-fidelity security auditing and vulnerability detection for smart contracts and Web3 projects.
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#use-cases">Use Cases</a> •
  <a href="#evidence">Evidence</a> •
  <a href="#setup">Setup</a>
</p>

---

## Overview
**SolSkill Auditor** is a forensic-grade security auditing layer designed for the Web3 ecosystem. It performs deep static analysis and bytecode decompilation to identify critical vulnerabilities, ensuring that smart contracts are safe from reentrancy, overflows, and unauthorized access before deployment.

## Features
- **Vulnerability Scanner**: Automated detection of Reentrancy, Overflow, and Unprotected Function patterns.
- **Bytecode Audit**: Integrated decompilation loop to verify logic consistency between source and executable.
- **Gas Limit Audit**: Identification of potential Denial of Service (DoS) vectors through gas exhaustion.
- **Forensic Reporting**: High-precision risk scoring and persistent audit logging for every scan.

## Use Cases
- **DeFi Security Audit**: Scan complex financial contracts for high-criticality vulnerabilities.
- **Rug-pull Prevention**: Verify contract logic for hidden mint functions or unprotected withdrawals.
- **Compliance Verification**: Audit smart contracts for industry-standard security benchmarks.

## Evidence: Tool in Action
<p align="center">
  <img src="SolSkill/demo/showcase.png" width="600" alt="SolSkill Auditor Showcase">
  <br>
  <i>Figure 1: Automated forensic scan identifying critical and medium-risk vulnerabilities.</i>
</p>

## Setup
1. **Target**: Place your smart contract in the audit directory.
2. **Scan**: Run `python SolSkill-Auditor.py --audit <file_name>`.
3. **Review**: Analyze the risk report and audit logs for forensic findings.

## Safety
A local-only security forge. Your smart contract code and audit findings never leave your local hardware.
