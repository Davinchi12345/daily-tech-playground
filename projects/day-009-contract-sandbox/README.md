# Day 009 — Contract Sandbox ⛓️

A Solidity smart-contract simulator that runs entirely in the browser — no
wallet, no real ETH, no testnet. You call functions on a tiny ETH **Vault**
contract as three different accounts and watch its state change, or watch
the call **revert** when a guard stops it.

**Skill it demonstrates:** Solidity — smart-contract state, `msg.sender`,
access control, modifiers, events, and revert behaviour.

## How it works

- **Account switcher:** Alice (the contract owner), Bob, and Carol, each
  with a 10 ETH wallet. Whoever you pick becomes `msg.sender` for the next
  call — that single fact decides what the contract allows.
- **Calls:** `deposit()` (payable), `withdraw(amount)`, and the owner-only
  `pause()` / `unpause()`, with an amount input and slider.
- **Guards that visibly revert:** withdrawing more than your vault balance,
  pausing as a non-owner (`onlyOwner`), and depositing while paused
  (`whenNotPaused`) all fail with the exact `require` message — state rolls
  back, but the simulated gas is still spent, just like on-chain.
- **Live state panel:** vault total, paused/active status, owner, gas
  spent, and a per-account wallet/vault ledger.
- **Transaction & event log:** every call is recorded with its outcome,
  emitted event (`Deposited`, `Withdrawn`), and gas-style cost.
- **Six guided challenges** walk you through the interesting paths —
  including deliberately causing reverts — ending in a results summary.
- The contract source is shown on the page, with a dark/light toggle and a
  responsive glass/gradient design. One self-contained HTML file, no
  external assets.

## Companion file

[`Vault.sol`](Vault.sol) is the real Solidity contract being simulated —
`mapping` balances, `onlyOwner` and `whenNotPaused` modifiers, events, and
a checks-effects-interactions withdraw. It compiles with Solidity ^0.8.20
(for example in Remix) if you want to deploy it to a testnet yourself.

## Contact

- 📧 Email: [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com)
- 🐦 Twitter/X: [@vinchixx](https://x.com/vinchixx)

---

Built by **David Oyedeji** · 📧 [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com) · 🐦 [@vinchixx](https://x.com/vinchixx)
