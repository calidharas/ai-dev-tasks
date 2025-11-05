# 🚀 Quick Start Guide - Memecoin Risk Management

## ⚠️ Read This First!
This is **EDUCATIONAL ONLY**. Memecoins are extremely risky. Most people lose money.

## 🎯 Run The Examples

### Option 1: Complete Interactive Simulation (RECOMMENDED)
```bash
python complete_example.py
```
This shows you everything step-by-step!

### Option 2: Individual Tools

```bash
# Learn position sizing & stop losses
python memecoin_risk_manager.py

# Learn portfolio tracking
python portfolio_tracker.py

# Learn advanced stop losses
python stop_loss_calculator.py
```

## 🧠 The Core Concepts (5 Minutes)

### 1. Never Risk More Than 2%
```python
from memecoin_risk_manager import RiskManager

rm = RiskManager(total_money=1000)
risk_amount = rm.calculate_position_size(risk_percentage=2)
# Result: $20 - that's ALL you should risk per trade!
```

**Why?** So you can survive 50 losing trades in a row instead of just 2.

---

### 2. Always Use Stop Losses
```python
from stop_loss_calculator import StopLossCalculator

calc = StopLossCalculator()
stop_price = calc.fixed_percentage_stop(entry_price=1.00, stop_percentage=10)
# Result: $0.90 - sell at this price if it drops!
```

**Why?** Memecoins can drop 90% in minutes. Stop losses protect you.

---

### 3. Calculate Correct Position Size
```python
# How many coins should I buy?
num_coins = rm.calculate_coins_to_buy(
    entry_price=1.00,
    risk_amount=20.00,
    stop_loss_percentage=10
)
# Result: 200 coins
# If stop hits, you lose exactly $20 (as planned!)
```

---

### 4. Track Everything
```python
from portfolio_tracker import PortfolioTracker

portfolio = PortfolioTracker(starting_balance=1000)

# Open a position
portfolio.open_position("DOGE", entry_price=0.08, num_coins=1000, stop_loss=0.072)

# Check it later
current_prices = {"DOGE": 0.085}
stop_hits = portfolio.update_prices(current_prices)

# Close when needed
portfolio.close_position("DOGE", 0.085, reason="Take Profit")
```

---

## 📊 Quick Example: Complete Trade

```python
from memecoin_risk_manager import RiskManager
from stop_loss_calculator import StopLossCalculator

# 1. Setup
rm = RiskManager(total_money=1000)
calc = StopLossCalculator()

# 2. Plan the trade
entry_price = 0.50
risk_amount = rm.calculate_position_size(risk_percentage=2)  # $20
stop_price = calc.fixed_percentage_stop(entry_price, 10)     # $0.45
num_coins = rm.calculate_coins_to_buy(entry_price, risk_amount, 10)  # 400 coins

# 3. Execute
# Buy 400 coins at $0.50 (costs $200)
# Set stop loss at $0.45

# 4. Outcomes
# ✅ If price goes to $0.65: Profit $60 (30% gain!)
# ❌ If stop hits at $0.45: Loss $20 (exactly 2% of account)
```

## 🎯 The 3 Most Important Rules

1. **Only risk 1-2% per trade**
   - Can survive 50+ losses in a row
   - Gives you time to learn

2. **Always use stop losses**
   - Protects from catastrophic losses
   - Takes emotions out of exits

3. **Only trade money you can afford to lose**
   - Never use rent/food/bill money
   - Imagine it's already gone

## 📚 What to Learn Next

1. **Start Here:** Run `python complete_example.py`
2. **Read:** `MEMECOIN_TRADING_GUIDE.md` (comprehensive guide)
3. **Practice:** Use the tools with paper trades
4. **Advanced:** Learn trailing stops and portfolio heat

## ⚠️ Reality Check

- **70-90% of traders lose money**
- **95% of memecoins go to zero**
- **This is closer to gambling than investing**
- **Risk management won't guarantee profits**
- **But it WILL help you survive longer**

## 🆘 Red Flags - Stop Trading If:

- ❌ You can't sleep because of positions
- ❌ You're using money you need for bills
- ❌ You're taking bigger and bigger risks
- ❌ You're not using stop losses
- ❌ You feel desperate or stressed constantly

## 💡 Better Alternatives

Before trading memecoins, consider:
- Index funds (boring but works)
- Learning to code (turn time into money)
- Bitcoin/Ethereum (still risky, less than memecoins)
- Building a business (direct control over results)

## 📖 Full Documentation

For everything, read: **`MEMECOIN_TRADING_GUIDE.md`**

---

**Stay safe, and remember: The goal is to NOT LOSE EVERYTHING while you learn!** 🛡️
