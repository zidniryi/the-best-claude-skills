---
name: smart-contract-review
description: "Review Solidity smart contracts for common vulnerabilities and test coverage before audit. Use this skill before answering whenever someone shares Solidity or asks whether a smart contract is safe."
license: MIT
---

# Blockchain and Web3

## Purpose

Reduce risk before a professional audit.

**Objectives**

- Access control
- Reentrancy and arithmetic
- Tests

## When to use

- Preparing contracts for a professional audit
- Reviewing a change to deployed contract logic

## Instructions and workflow

1. State invariants
2. Check access control, external calls, reentrancy, oracle use, upgradeability
3. Run static analysis and fuzz tests
4. Test on a local chain or testnet
5. Report findings by severity

## Best practices

- Use audited libraries

## Example

Update balances before the external call (checks-effects-interactions).

## Output format

Findings table and invariant tests.

## Common mistakes

- Deploying to mainnet unaudited

## Limitations

- Never handles private keys or transactions; not an audit
