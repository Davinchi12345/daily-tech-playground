// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title Vault — the contract simulated by Day 009 Contract Sandbox.
/// @notice A minimal ETH vault: anyone can deposit and withdraw their own
///         funds, while the owner can pause the contract in an emergency.
///         The web page replays these exact rules in the browser, including
///         which calls revert and why.
contract Vault {
    address public owner;
    bool public paused;

    /// @notice How much ETH each address currently has in the vault.
    mapping(address => uint256) public balances;

    event Deposited(address indexed user, uint256 amount);
    event Withdrawn(address indexed user, uint256 amount);
    event Paused(address indexed by);
    event Unpaused(address indexed by);

    constructor() {
        owner = msg.sender;
    }

    /// @notice Only the deploying address may call functions with this guard.
    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    /// @notice Emergency stop: while paused, money cannot move.
    modifier whenNotPaused() {
        require(!paused, "Paused");
        _;
    }

    /// @notice Deposit ETH into your vault balance.
    function deposit() external payable whenNotPaused {
        require(msg.value > 0, "Send ETH");
        balances[msg.sender] += msg.value;
        emit Deposited(msg.sender, msg.value);
    }

    /// @notice Withdraw up to your full vault balance back to your wallet.
    /// @dev Balance is reduced before sending (checks-effects-interactions),
    ///      which guards against reentrancy.
    function withdraw(uint256 amount) external whenNotPaused {
        require(amount > 0, "Amount must be positive");
        require(balances[msg.sender] >= amount, "Insufficient balance");
        balances[msg.sender] -= amount;
        (bool sent, ) = payable(msg.sender).call{value: amount}("");
        require(sent, "Transfer failed");
        emit Withdrawn(msg.sender, amount);
    }

    function pause() external onlyOwner {
        require(!paused, "Already paused");
        paused = true;
        emit Paused(msg.sender);
    }

    function unpause() external onlyOwner {
        require(paused, "Not paused");
        paused = false;
        emit Unpaused(msg.sender);
    }

    /// @notice Total ETH held by the vault.
    function totalHeld() external view returns (uint256) {
        return address(this).balance;
    }
}
