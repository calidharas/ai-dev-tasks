"""
COMPLETE MEMECOIN TRADING EXAMPLE
==================================
This shows how to use ALL the risk management tools together!

⚠️  REMEMBER: This is EDUCATIONAL ONLY!
    Real trading is much more complex and risky.
"""

from memecoin_risk_manager import RiskManager, print_golden_rules
from portfolio_tracker import PortfolioTracker
from stop_loss_calculator import StopLossCalculator, TrailingStopTracker


def simulate_memecoin_trade():
    """
    A complete example of how to trade a memecoin SAFELY
    """

    print("="*80)
    print(" 🎓 COMPLETE MEMECOIN TRADING SIMULATION 🎓")
    print("="*80)
    print("\nThis example shows you the CORRECT way to trade memecoins")
    print("using proper risk management.\n")

    # Show the rules first!
    print_golden_rules()

    input("\nPress Enter to start the simulation...")

    # =========================================================================
    # STEP 1: Setup
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 1: SETUP YOUR TRADING ACCOUNT")
    print("="*80)

    starting_money = 1000
    print(f"\nYou have ${starting_money} to trade with.")
    print("First, let's set up your risk management system...")

    risk_manager = RiskManager(total_money=starting_money)
    portfolio = PortfolioTracker(starting_balance=starting_money)

    input("\nPress Enter to continue...")

    # =========================================================================
    # STEP 2: Find a coin and plan the trade
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 2: YOU FOUND A MEMECOIN!")
    print("="*80)

    print("\nLet's say you found 'MOONDOG' coin at $0.001")
    print("You think it might go up... but you're not sure.")
    print("\nLet's calculate how to trade this SAFELY:")

    coin_name = "MOONDOG"
    entry_price = 0.001

    # Calculate how much to risk (2% rule)
    risk_percentage = 2
    risk_amount = risk_manager.calculate_position_size(risk_percentage=risk_percentage)

    input("\nPress Enter to continue...")

    # Calculate stop loss (10% below entry)
    stop_loss_pct = 10
    calc = StopLossCalculator()
    stop_price = calc.fixed_percentage_stop(entry_price, stop_loss_pct)

    input("\nPress Enter to continue...")

    # Calculate how many coins to buy
    num_coins = risk_manager.calculate_coins_to_buy(
        entry_price=entry_price,
        risk_amount=risk_amount,
        stop_loss_percentage=stop_loss_pct
    )

    input("\nPress Enter to make the trade...")

    # =========================================================================
    # STEP 3: Open the position
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 3: OPEN THE POSITION")
    print("="*80)

    portfolio.open_position(
        coin_name=coin_name,
        entry_price=entry_price,
        num_coins=num_coins,
        stop_loss=stop_price
    )

    portfolio.get_risk_exposure()

    input("\nPress Enter to see what happens next...")

    # =========================================================================
    # STEP 4: Price movements
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 4: MONITORING YOUR POSITION")
    print("="*80)

    print("\n⏰ 1 HOUR LATER...")
    print("The price moved up to $0.0011 (10% profit!)")

    current_prices = {coin_name: 0.0011}
    portfolio.update_prices(current_prices)

    input("\nPress Enter to continue...")

    print("\n⏰ 2 HOURS LATER...")
    print("The price is now $0.0013 (30% profit!!)")

    current_prices = {coin_name: 0.0013}
    portfolio.update_prices(current_prices)

    print("\n💡 At this point, you could:")
    print("   1. Take profits (sell now)")
    print("   2. Use a trailing stop to protect gains")
    print("   3. Move your stop loss up (manually)")
    print("\nLet's use a trailing stop to lock in some profit...")

    input("\nPress Enter to set trailing stop...")

    # =========================================================================
    # STEP 5: Trailing stop
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 5: USING A TRAILING STOP")
    print("="*80)

    print("\nWe'll set a 15% trailing stop.")
    print("This means:")
    print("  - Stop follows price up")
    print("  - If price drops 15% from the high, we sell")
    print("  - We lock in profits!\n")

    trailing_stop = TrailingStopTracker(entry_price=entry_price, trail_percentage=15)

    # Update with current price
    print("\nUpdating trailing stop with current price ($0.0013)...")
    trailing_stop.update(0.0013)

    input("\nPress Enter to see more price action...")

    print("\n⏰ 3 HOURS LATER...")
    print("Price pumps to $0.0018 (80% profit!!!)")
    result = trailing_stop.update(0.0018)

    input("\nPress Enter to continue...")

    print("\n⏰ 4 HOURS LATER...")
    print("Price drops to $0.0016 (still 60% profit)")
    result = trailing_stop.update(0.0016)

    input("\nPress Enter to continue...")

    print("\n⏰ 5 HOURS LATER...")
    print("Price drops to $0.0015 (still 50% profit)")
    result = trailing_stop.update(0.0015)

    input("\nPress Enter to continue...")

    print("\n⏰ 6 HOURS LATER...")
    print("Price drops to $0.00145 (45% profit)")
    result = trailing_stop.update(0.00145)

    input("\nPress Enter to continue...")

    # =========================================================================
    # STEP 6: Stop loss hits!
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 6: TRAILING STOP IS HIT!")
    print("="*80)

    print("\n⏰ 7 HOURS LATER...")
    print("Price continues dropping to $0.00138...")
    result = trailing_stop.update(0.00138)

    if result == 'SELL':
        exit_price = 0.00138
        print(f"\n✅ EXECUTING SALE at ${exit_price}...")

        # Close position in portfolio
        portfolio.close_position(coin_name, exit_price, reason="Trailing Stop Hit")

    input("\nPress Enter to see final results...")

    # =========================================================================
    # STEP 7: Results
    # =========================================================================
    print("\n" + "="*80)
    print("STEP 7: FINAL RESULTS")
    print("="*80)

    current_prices = {}  # No positions left
    portfolio.show_summary(current_prices)
    portfolio.show_trade_history()

    # =========================================================================
    # STEP 8: What we learned
    # =========================================================================
    print("\n" + "="*80)
    print("🎓 WHAT HAPPENED & WHY IT'S IMPORTANT")
    print("="*80)

    print("""
✅ WHAT WENT RIGHT:

1. We only risked 2% of our account ($20)
   → One bad trade wouldn't destroy us

2. We used a stop loss
   → Protected us from huge losses

3. We used a trailing stop after profits
   → Locked in gains instead of riding it back down to nothing

4. We made ~38% profit while only risking $20!
   → That's good risk management paying off

5. We SOLD when our rule was triggered
   → Didn't let emotions (greed, hope) control us


📊 THE MATH:
   Starting Balance: $1,000.00
   Amount Risked: $20.00 (2%)
   Profit Made: ~$38
   New Balance: $1,038

   Return on Investment: 3.8%
   Return on Risk: 190% ($38 profit on $20 risked)


💡 WHY THIS MATTERS:

If you can make 3-5% per month consistently, that's:
→ 36-60% per year
→ Better than most professional traders!

You don't need to hit a 1000x moonshot.
Small, consistent, well-managed wins add up!


🚨 WHAT COULD'VE GONE WRONG:

Without risk management:
❌ No stop loss → Might've held as it crashed to $0.0002
❌ Risked 50% → Would need 100% gain to recover from 50% loss
❌ No trailing stop → Might've held through $0.0018 back to $0.0005
❌ Emotional trading → Buy high (FOMO), sell low (panic)


🎯 THE MAIN LESSON:

Professional traders focus on RISK first, profits second.
They know they'll have losing trades - that's normal.
But they make sure:
1. Losses are small and controlled
2. Wins are bigger than losses
3. They follow the plan, not emotions

That's how you survive and profit long-term!
    """)

    print("\n" + "="*80)
    print("END OF SIMULATION")
    print("="*80)


def show_worst_case_scenario():
    """
    Show what happens when the trade goes against you
    """

    print("\n\n" + "="*80)
    print("💀 WORST CASE SCENARIO (But still okay!)")
    print("="*80)

    print("""
Let's see what would've happened if the trade went BAD:

Scenario: You buy MOONDOG at $0.001
          Price immediately drops
          Your 10% stop loss triggers at $0.0009

Result:
   Amount Risked: $20.00
   Amount Lost: $20.00 (exactly what we planned!)
   Remaining Balance: $980.00
   Account Down: 2%

To recover:
   Need to make 2.04% on next trade to break even
   That's totally doable!

Compare to NO STOP LOSS:
   Price could drop 50%, 80%, even 100%
   You'd lose $100, $160, or $200!
   Need 10%, 20%, or impossible gains to recover

See the difference?
🛑 Stop losses save you from catastrophic losses!
    """)


def show_overtrading_danger():
    """
    Show what happens if you ignore the 2% rule
    """

    print("\n\n" + "="*80)
    print("⚠️  DANGER: WHAT IF YOU IGNORE THE 2% RULE?")
    print("="*80)

    print("""
Bad Idea: "I'll risk 50% per trade to get rich quick!"

Starting balance: $1,000

Trade 1: Risk $500 (50%)
   ❌ Loss (stop hit)
   Balance: $500

Trade 2: Risk $250 (50% of remaining)
   ❌ Loss (stop hit)
   Balance: $250

Trade 3: Risk $125 (50% of remaining)
   ❌ Loss (stop hit)
   Balance: $125

After just 3 losing trades:
→ You lost $875 (87.5% of your money!)
→ You need 700% gains to break even
→ You're probably done trading

---

Good Idea: Follow the 2% rule

Starting balance: $1,000

Trade 1: Risk $20 (2%)
   ❌ Loss
   Balance: $980

Trade 2: Risk $19.60 (2%)
   ❌ Loss
   Balance: $960.40

Trade 3: Risk $19.21 (2%)
   ❌ Loss
   Balance: $941.19

After 3 losing trades:
→ You lost $58.81 (5.9% of your money)
→ You need 6.2% gains to break even
→ You can keep trading!

---

💎 THE DIFFERENCE IS SURVIVAL!

With 2% risk:
→ Can survive 30+ losing trades in a row
→ Just need a few wins to profit overall
→ You stay in the game

With 50% risk:
→ 2-3 losses and you're basically out
→ Need unrealistic wins to recover
→ You're gambling, not trading
    """)


if __name__ == "__main__":
    # Run the main simulation
    simulate_memecoin_trade()

    # Show additional scenarios
    show_worst_case_scenario()
    show_overtrading_danger()

    print("\n" + "🌟"*40)
    print("REMEMBER THE GOLDEN RULES:")
    print("🌟"*40)
    print("""
    1. Only risk 1-2% per trade
    2. Always use stop losses
    3. Only trade with money you can afford to lose
    4. Control emotions - follow your rules
    5. Memecoins are extremely risky
    6. You don't need 1000x gains - consistent small wins matter

    If you choose to trade, AT LEAST use proper risk management!
    It won't guarantee profits, but it will help you survive.

    Good luck, and stay safe! 🍀
    """)
    print("🌟"*40 + "\n")
