---
name: crypto-mining-blockchain-ops
description: Cryptocurrency mining engineering (PoW hashrate, network difficulty, electricity kWh & thermal BTU/h cooling, break-even ROI, ASIC/GPU Stratum pools), blockchain consensus (PoW/PoS), EVM/Solidity gas & security patterns, Solana/UTXO models, and cold-storage key custody. Use for mining operations, blockchain architecture, or crypto infrastructure.
---

# Crypto Mining Engineering & Blockchain Operations

Technical reference + deterministic Python calculator (`scripts/crypto_mining_calc.py`) for PoW mining physics, farm power/cooling, staking/APY math, and EVM/Solana operations.

## Core Mining & Blockchain Engineering Laws

### 1. Proof-of-Work (PoW) Mining Mathematics
- **Expected blocks/day (Bitcoin SHA-256d):**
  $$\text{Expected Coins/Day} = \frac{H \cdot 86400}{D \cdot 2^{32}} \cdot R_{\text{block}}$$
  where $H$ is miner hashrate ($\text{H/s}$), $D$ is network difficulty, and $R_{\text{block}}$ is block subsidy + fees.
- **Energy Efficiency:** $J/\text{TH} = \frac{P_{\text{watts}}}{H_{\text{TH/s}}}$.
- **Electricity Cost & Profit:**
  $$\text{Daily Power Cost} = \frac{P_{\text{watts}}}{1000} \cdot 24 \cdot C_{\text{kWh}}$$
- **Thermal Cooling Requirement:** Virtually $100\%$ of electrical power becomes heat:
  $$\dot{Q}_{\text{BTU/h}} = P_{\text{watts}} \cdot 3.41214$$
  For continuous mining circuits (NEC 210.20), size breakers/PDUs at $\ge 125\%$ of continuous amp draw.

### 2. PoS Staking & DeFi Yield Math
- **APY from APR ($n$ compounding periods/year):** $\text{APY} = \left(1 + \frac{\text{APR}}{n}\right)^n - 1$.
- **Impermanent Loss (50/50 Constant-Product AMM $x \cdot y = k$ for price ratio $r = P_{\text{new}}/P_{\text{init}}$):**
  $$\text{IL} = \frac{2\sqrt{r}}{1 + r} - 1$$

### 3. Smart Contract & Key Custody Guardrails
- **CEI Pattern (Solidity):** Always Checks $\rightarrow$ Effects $\rightarrow$ Interactions + `ReentrancyGuard` + SafeERC20.
- **Custody:** Hardware/air-gapped multisig ($M$-of-$N$) for treasury; never store seed phrases or private keys in `.env`, git repos, or clipboard scripts.

## Deterministic CLI
```bash
python scripts/crypto_mining_calc.py mining --hashrate-ths 200 --watts 3500 --kwh-cost 0.06 --difficulty 105000000000000 --reward 3.125 --btc-price 95000 --pool-fee-pct 1.0
python scripts/crypto_mining_calc.py thermal --total-watts 14000 --voltage 240
python scripts/crypto_mining_calc.py il --price-ratio 2.0
```
