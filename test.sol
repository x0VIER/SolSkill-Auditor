// [FORENSIC TARGET] Vulnerable Smart Contract for SolSkill Validation
pragma solidity ^0.8.0;

contract Vulnerable {
    mapping(address => uint) public balances;

    function withdraw() public {
        uint bal = balances[msg.sender];
        require(bal > 0);

        (bool sent, ) = msg.sender.call{value: bal}(""); // [CRITICAL] Reentrancy Pattern
        require(sent, "Failed to send Ether");

        balances[msg.sender] = 0;
    }

    function deposit() public payable {
        balances[msg.sender] += msg.value; // [INFO] Simple Overflow check
    }
}