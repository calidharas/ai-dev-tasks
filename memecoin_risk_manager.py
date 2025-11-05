"""
MEMECOIN RISK MANAGEMENT SYSTEM
================================
Educational tool for learning about risk management in trading.

⚠️  WARNING: This is for EDUCATIONAL PURPOSES ONLY!
    - Memecoins are EXTREMELY risky
    - Most people LOSE money trading memecoins
    - Never invest more than you can afford to lose completely
    - This is NOT financial advice
"""

class RiskManager:
    """
    Think of this as your "Financial Bodyguard"
    It protects you from losing too much money!
    """

    def __init__(self, total_money):
        """
        Initialize your risk manager

        Args:
            total_money: How much total money you have to trade with

        Example:
            If you have $1000, you'd do: RiskManager(1000)
        """
        self.total_money = total_money
        self.starting_money = total_money  # Remember where we started
        self.positions = {}  # Tracks what coins you own

    def calculate_position_size(self, risk_percentage=2):
        """
        HOW MUCH SHOULD YOU BUY?

        The #1 Rule: Never risk more than 1-2% of your money on ONE trade!

        Why? Imagine you have $1000:
        - If you risk 2% ($20) per trade, you can survive 50 losing trades
        - If you risk 50% ($500) per trade, just 2 losses and you're broke!

        Args:
            risk_percentage: What % of your money to risk (default: 2%)

        Returns:
            How much money to use for this trade
        """
        if risk_percentage < 0.5 or risk_percentage > 5:
            print("⚠️  WARNING: Risk percentage should be between 0.5% and 5%")
            print("   Going higher is VERY dangerous!")

        risk_amount = self.total_money * (risk_percentage / 100)

        print(f"\n💰 Position Size Calculator")
        print(f"   Total Money: ${self.total_money:.2f}")
        print(f"   Risk Percentage: {risk_percentage}%")
        print(f"   Amount to Risk: ${risk_amount:.2f}")
        print(f"\n   👉 This means if this trade goes to ZERO,")
        print(f"      you only lose ${risk_amount:.2f}, not everything!")

        return risk_amount

    def calculate_stop_loss(self, entry_price, stop_loss_percentage=10):
        """
        WHEN SHOULD YOU EXIT A LOSING TRADE?

        A "stop loss" is like an emergency exit. It automatically sells
        when the price drops too much, so you don't lose everything!

        Example:
            - You buy a coin at $1.00
            - You set 10% stop loss
            - If price drops to $0.90, you automatically sell
            - You lose 10% instead of possibly 50%, 80%, or 100%!

        Args:
            entry_price: The price you bought at
            stop_loss_percentage: How much loss you can tolerate (default: 10%)

        Returns:
            The price where you should sell to cut your losses
        """
        stop_price = entry_price * (1 - stop_loss_percentage / 100)
        max_loss = entry_price - stop_price

        print(f"\n🛑 Stop Loss Calculator")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Stop Loss %: {stop_loss_percentage}%")
        print(f"   Stop Price: ${stop_price:.6f}")
        print(f"   Max Loss per coin: ${max_loss:.6f}")
        print(f"\n   👉 If price hits ${stop_price:.6f}, SELL IMMEDIATELY!")
        print(f"      Don't hope it will go back up - cut your losses!")

        return stop_price

    def calculate_coins_to_buy(self, entry_price, risk_amount, stop_loss_percentage=10):
        """
        HOW MANY COINS SHOULD YOU BUY?

        This is tricky! You need to calculate based on your risk and stop loss.

        Math Example:
            - You want to risk $20
            - Coin price: $1.00
            - Stop loss: 10% (so you'll sell at $0.90)
            - Loss per coin: $0.10
            - Coins to buy: $20 / $0.10 = 200 coins

        Args:
            entry_price: Price of the coin
            risk_amount: How much money you want to risk
            stop_loss_percentage: Your stop loss %

        Returns:
            Number of coins to buy
        """
        stop_price = entry_price * (1 - stop_loss_percentage / 100)
        loss_per_coin = entry_price - stop_price

        if loss_per_coin == 0:
            print("⚠️  ERROR: Stop loss can't be 0%!")
            return 0

        coins_to_buy = risk_amount / loss_per_coin
        total_cost = coins_to_buy * entry_price

        print(f"\n🎯 Position Calculator")
        print(f"   Risk Amount: ${risk_amount:.2f}")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Stop Loss: {stop_loss_percentage}% (${stop_price:.6f})")
        print(f"   Loss per coin: ${loss_per_coin:.6f}")
        print(f"\n   📊 RESULT:")
        print(f"   Buy {coins_to_buy:.2f} coins")
        print(f"   Total Cost: ${total_cost:.2f}")
        print(f"\n   If stop loss hits, you lose: ${risk_amount:.2f} (exactly what you planned!)")

        return coins_to_buy

    def add_position(self, coin_name, entry_price, num_coins, stop_loss_price):
        """
        Record a trade you made

        Args:
            coin_name: Name of the memecoin (e.g., "DOGE")
            entry_price: Price you bought at
            num_coins: How many coins you bought
            stop_loss_price: The price where you'll sell if it drops
        """
        total_invested = entry_price * num_coins

        self.positions[coin_name] = {
            'entry_price': entry_price,
            'num_coins': num_coins,
            'stop_loss': stop_loss_price,
            'invested': total_invested
        }

        self.total_money -= total_invested

        print(f"\n✅ Position Added: {coin_name}")
        print(f"   Invested: ${total_invested:.2f}")
        print(f"   Remaining Cash: ${self.total_money:.2f}")

    def check_position(self, coin_name, current_price):
        """
        Check if you should sell a position

        Args:
            coin_name: The coin to check
            current_price: Current market price

        Returns:
            'SELL' if stop loss hit, 'HOLD' if still okay
        """
        if coin_name not in self.positions:
            print(f"⚠️  You don't own {coin_name}")
            return None

        position = self.positions[coin_name]
        current_value = position['num_coins'] * current_price
        profit_loss = current_value - position['invested']
        profit_loss_pct = (profit_loss / position['invested']) * 100

        print(f"\n📊 Position Check: {coin_name}")
        print(f"   Entry Price: ${position['entry_price']:.6f}")
        print(f"   Current Price: ${current_price:.6f}")
        print(f"   Coins Owned: {position['num_coins']:.2f}")
        print(f"   Invested: ${position['invested']:.2f}")
        print(f"   Current Value: ${current_value:.2f}")
        print(f"   Profit/Loss: ${profit_loss:.2f} ({profit_loss_pct:+.2f}%)")
        print(f"   Stop Loss: ${position['stop_loss']:.6f}")

        if current_price <= position['stop_loss']:
            print(f"\n   🚨 STOP LOSS HIT! SELL NOW!")
            print(f"      Price dropped to your stop loss level.")
            return 'SELL'
        else:
            distance_to_stop = ((current_price - position['stop_loss']) / current_price) * 100
            print(f"\n   ✅ Still safe - {distance_to_stop:.1f}% above stop loss")
            return 'HOLD'

    def get_portfolio_summary(self):
        """
        See how you're doing overall
        """
        total_position_value = 0

        print(f"\n" + "="*50)
        print(f"📈 PORTFOLIO SUMMARY")
        print(f"="*50)
        print(f"Cash Available: ${self.total_money:.2f}")
        print(f"Active Positions: {len(self.positions)}")

        for coin, pos in self.positions.items():
            value = pos['invested']  # We don't know current price here
            total_position_value += value
            print(f"  - {coin}: ${value:.2f} invested")

        total_portfolio = self.total_money + total_position_value
        overall_pl = total_portfolio - self.starting_money
        overall_pl_pct = (overall_pl / self.starting_money) * 100

        print(f"\nTotal Portfolio Value: ${total_portfolio:.2f}")
        print(f"Started With: ${self.starting_money:.2f}")
        print(f"Overall P/L: ${overall_pl:.2f} ({overall_pl_pct:+.2f}%)")
        print(f"="*50)

        return total_portfolio


# =============================================================================
# SIMPLE RULES TO REMEMBER (ELI15)
# =============================================================================

def print_golden_rules():
    """
    The most important rules for not losing all your money!
    """
    print("\n" + "🌟" * 25)
    print("GOLDEN RULES OF MEMECOIN TRADING")
    print("🌟" * 25)
    print("""
1. 💰 THE 1-2% RULE
   Never risk more than 1-2% of your total money on ONE trade.
   Why? So one bad trade doesn't destroy you.

2. 🛑 ALWAYS USE STOP LOSSES
   Decide BEFORE you buy: "At what price will I admit I was wrong?"
   Memecoins can drop 50-90% in MINUTES. Stop losses save you.

3. 🎲 ONLY RISK WHAT YOU CAN LOSE
   Seriously. Imagine the money is GONE before you even start.
   Never use rent money, food money, or money you need.

4. 📉 MOST MEMECOINS GO TO ZERO
   For every DOGE that made it, 1000+ coins died.
   This is closer to a casino than investing.

5. 🧠 EMOTION IS YOUR ENEMY
   - Don't buy because of FOMO (Fear Of Missing Out)
   - Don't hold because of hope
   - Follow YOUR rules, not your feelings

6. 📚 LEARN FIRST, TRADE LATER
   Practice with fake money (paper trading) first.
   Losing fake money hurts way less than real money.

7. 🚫 DON'T USE LEVERAGE
   Leverage means borrowing money to trade.
   It's a great way to lose MORE than you started with.

8. ⏰ MEMECOINS ARE 24/7
   The market never sleeps. You can wake up to huge losses.
   That's why stop losses are critical!
    """)
    print("🌟" * 25 + "\n")


if __name__ == "__main__":
    # Show the rules first!
    print_golden_rules()

    print("\n" + "="*70)
    print("EXAMPLE: How to use this Risk Management System")
    print("="*70)

    # Example usage
    print("\n--- SCENARIO ---")
    print("You have $1,000 to trade with.")
    print("You found a memecoin at $0.50 that you want to buy.")
    print("Let's see how to do this SAFELY...")

    # Step 1: Create risk manager
    rm = RiskManager(total_money=1000)

    # Step 2: Calculate how much to risk (2% of $1000 = $20)
    risk_amount = rm.calculate_position_size(risk_percentage=2)

    # Step 3: Set your stop loss (10% below entry)
    entry_price = 0.50
    stop_price = rm.calculate_stop_loss(entry_price, stop_loss_percentage=10)

    # Step 4: Calculate how many coins to buy
    num_coins = rm.calculate_coins_to_buy(entry_price, risk_amount, stop_loss_percentage=10)

    # Step 5: Record the position
    rm.add_position("MEMECOIN", entry_price, num_coins, stop_price)

    # Step 6: Check position at different prices
    print("\n\n--- LATER: Checking how we're doing ---")

    print("\n📈 Scenario 1: Price went UP to $0.60")
    rm.check_position("MEMECOIN", 0.60)

    print("\n📉 Scenario 2: Price went DOWN to $0.45 (hit stop loss!)")
    rm.check_position("MEMECOIN", 0.45)

    # Portfolio summary
    rm.get_portfolio_summary()

    print("\n\n" + "💡" * 35)
    print("FINAL THOUGHTS:")
    print("💡" * 35)
    print("""
This system helps you:
✅ Not lose everything on one bad trade
✅ Know exactly how much you're risking
✅ Exit losing trades before they destroy you
✅ Stay disciplined and follow rules

But remember:
❌ No system guarantees profits
❌ Memecoins are EXTREMELY risky
❌ Most traders lose money
❌ This is gambling, not investing

Only you can decide if this is worth the risk.
If you do trade, AT LEAST use risk management!
    """)
    print("💡" * 35 + "\n")
