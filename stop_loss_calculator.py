"""
ADVANCED STOP LOSS CALCULATOR
==============================
Different types of stop losses explained simply!

⚠️ STOP LOSSES ARE YOUR FRIEND!
   They protect you from huge losses. Use them ALWAYS!
"""


class StopLossCalculator:
    """
    Calculate different types of stop losses for your trades
    """

    @staticmethod
    def fixed_percentage_stop(entry_price, stop_percentage=10):
        """
        FIXED PERCENTAGE STOP LOSS (Most Common & Simple!)

        This is the easiest: "I'll sell if it drops X%"

        Example:
            - Buy at $1.00
            - Set 10% stop
            - Sell at $0.90

        Good for: Beginners, most situations

        Args:
            entry_price: Price you bought at
            stop_percentage: How much loss to tolerate (default 10%)

        Returns:
            Stop loss price
        """
        stop_price = entry_price * (1 - stop_percentage / 100)

        print(f"\n🛑 FIXED PERCENTAGE STOP LOSS")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Stop Percentage: {stop_percentage}%")
        print(f"   ➡️  Stop Loss Price: ${stop_price:.6f}")
        print(f"\n   If price hits ${stop_price:.6f}, sell immediately!")
        print(f"   You'll lose: {stop_percentage}%")

        return stop_price

    @staticmethod
    def fixed_dollar_stop(entry_price, num_coins, max_loss_dollars):
        """
        FIXED DOLLAR STOP LOSS

        "I only want to lose $X on this trade"

        Example:
            - Buy 100 coins at $1.00 each ($100 total)
            - Max loss: $20
            - Stop at: $0.80 per coin

        Good for: When you want exact dollar risk control

        Args:
            entry_price: Price you bought at
            num_coins: How many coins you have
            max_loss_dollars: Maximum $ you want to lose

        Returns:
            Stop loss price
        """
        loss_per_coin = max_loss_dollars / num_coins
        stop_price = entry_price - loss_per_coin
        total_value = entry_price * num_coins

        print(f"\n🛑 FIXED DOLLAR STOP LOSS")
        print(f"   Entry Price: ${entry_price:.6f} × {num_coins:.2f} coins")
        print(f"   Total Value: ${total_value:.2f}")
        print(f"   Max Loss Allowed: ${max_loss_dollars:.2f}")
        print(f"   ➡️  Stop Loss Price: ${stop_price:.6f}")
        print(f"\n   If price hits ${stop_price:.6f}, sell immediately!")
        print(f"   You'll lose exactly: ${max_loss_dollars:.2f}")

        return stop_price

    @staticmethod
    def trailing_stop_loss(entry_price, current_price, trail_percentage=10):
        """
        TRAILING STOP LOSS (Advanced but SUPER useful!)

        This one is cool! The stop loss MOVES UP with the price,
        but never moves down. It "trails" behind the price.

        Example:
            - Buy at $1.00, set 10% trailing stop
            - Initial stop: $0.90

            Price goes to $1.50:
            - New stop: $1.35 (10% below $1.50)
            - You're now guaranteed at least 35% profit!

            Price drops to $1.40:
            - Stop stays at $1.35 (doesn't move down)

            Price hits $1.35:
            - SELL! You made 35% profit instead of maybe losing later!

        Good for: Locking in profits as price goes up

        Args:
            entry_price: Price you bought at
            current_price: Current market price
            trail_percentage: How far below current price (default 10%)

        Returns:
            Current trailing stop price
        """
        trailing_stop = current_price * (1 - trail_percentage / 100)
        initial_stop = entry_price * (1 - trail_percentage / 100)

        # Never let stop go below initial
        actual_stop = max(trailing_stop, initial_stop)

        profit_loss_pct = ((current_price - entry_price) / entry_price) * 100

        print(f"\n🎯 TRAILING STOP LOSS")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Current Price: ${current_price:.6f} ({profit_loss_pct:+.2f}%)")
        print(f"   Trail Percentage: {trail_percentage}%")
        print(f"   ➡️  Current Stop: ${actual_stop:.6f}")

        if current_price > entry_price:
            protected_profit = ((actual_stop - entry_price) / entry_price) * 100
            print(f"\n   🎉 You're in profit!")
            print(f"   Protected profit: {protected_profit:.2f}%")
            print(f"   If price drops {trail_percentage}% from here, you'll still profit!")
        else:
            print(f"\n   📉 Still below entry, stop is at initial {trail_percentage}%")

        return actual_stop

    @staticmethod
    def support_level_stop(entry_price, support_level):
        """
        SUPPORT LEVEL STOP LOSS (Technical Analysis)

        Based on chart patterns. A "support" is a price level where
        the coin historically bounces back up.

        Example:
            - Coin keeps bouncing at $0.95
            - You buy at $1.05
            - Set stop just below support: $0.94
            - If it breaks support, it usually drops more - get out!

        Good for: If you know how to read charts

        Args:
            entry_price: Price you bought at
            support_level: The support price level

        Returns:
            Stop loss price (slightly below support)
        """
        # Set stop slightly below support (1% below)
        stop_price = support_level * 0.99

        distance_pct = ((entry_price - stop_price) / entry_price) * 100

        print(f"\n🛑 SUPPORT LEVEL STOP LOSS")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Support Level: ${support_level:.6f}")
        print(f"   ➡️  Stop Loss Price: ${stop_price:.6f} (1% below support)")
        print(f"   Distance: {distance_pct:.1f}%")
        print(f"\n   Why? If price breaks support, it often drops much more.")
        print(f"   Get out before the big drop!")

        return stop_price

    @staticmethod
    def time_based_stop(entry_price, entry_time_hours, max_hold_hours=24):
        """
        TIME-BASED STOP (For memecoins specifically!)

        Memecoins often pump and dump within hours.
        If you're not in profit after X hours, maybe get out?

        Example:
            - Buy a memecoin
            - If not profitable in 24 hours, sell
            - Don't hold bags forever hoping for recovery

        Good for: Pump and dump situations

        Args:
            entry_price: Price you bought at
            entry_time_hours: Hours since you bought (0 = just bought)
            max_hold_hours: Max hours to hold (default 24)

        Returns:
            Whether you should exit based on time
        """
        time_remaining = max_hold_hours - entry_time_hours
        should_exit = entry_time_hours >= max_hold_hours

        print(f"\n⏰ TIME-BASED EXIT CHECK")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Time Held: {entry_time_hours:.1f} hours")
        print(f"   Max Hold Time: {max_hold_hours} hours")
        print(f"   Time Remaining: {time_remaining:.1f} hours")

        if should_exit:
            print(f"\n   ⚠️  TIME LIMIT REACHED!")
            print(f"   Consider exiting this position.")
            print(f"   Memecoins rarely recover if they don't pump quickly.")
        else:
            print(f"\n   ⏳ Still within time limit")

        return should_exit

    @staticmethod
    def volatility_adjusted_stop(entry_price, average_daily_volatility_pct):
        """
        VOLATILITY-ADJUSTED STOP LOSS (Very Advanced!)

        Some coins swing wildly (high volatility).
        Set stops wider for volatile coins, tighter for stable ones.

        Example:
            - Low volatility coin (2% daily moves): 5% stop
            - High volatility coin (20% daily moves): 15% stop

        This prevents getting stopped out by normal price swings.

        Good for: When you understand volatility

        Args:
            entry_price: Price you bought at
            average_daily_volatility_pct: Average % the coin moves daily

        Returns:
            Recommended stop loss price
        """
        # Rule of thumb: stop = 1.5x daily volatility
        recommended_stop_pct = average_daily_volatility_pct * 1.5

        # But never less than 5%, never more than 20%
        recommended_stop_pct = max(5, min(20, recommended_stop_pct))

        stop_price = entry_price * (1 - recommended_stop_pct / 100)

        print(f"\n🛑 VOLATILITY-ADJUSTED STOP LOSS")
        print(f"   Entry Price: ${entry_price:.6f}")
        print(f"   Daily Volatility: {average_daily_volatility_pct:.1f}%")
        print(f"   ➡️  Recommended Stop: {recommended_stop_pct:.1f}%")
        print(f"   Stop Price: ${stop_price:.6f}")
        print(f"\n   Why? Volatile coins need wider stops to avoid false exits.")

        return stop_price, recommended_stop_pct


class TrailingStopTracker:
    """
    Tracks a trailing stop as price changes

    This is like having a robot that constantly adjusts your stop loss!
    """

    def __init__(self, entry_price, trail_percentage=10):
        """
        Start tracking a trailing stop

        Args:
            entry_price: Price you bought at
            trail_percentage: Trail distance (default 10%)
        """
        self.entry_price = entry_price
        self.trail_percentage = trail_percentage
        self.highest_price = entry_price  # Track the highest price seen
        self.current_stop = entry_price * (1 - trail_percentage / 100)

        print(f"\n✅ Trailing Stop Activated!")
        print(f"   Entry: ${entry_price:.6f}")
        print(f"   Trail: {trail_percentage}%")
        print(f"   Initial Stop: ${self.current_stop:.6f}")

    def update(self, new_price):
        """
        Update with a new price and recalculate stop

        Args:
            new_price: Current market price

        Returns:
            'SELL' if stop hit, 'HOLD' if still good
        """
        # Update highest price seen
        if new_price > self.highest_price:
            self.highest_price = new_price

        # Calculate new stop based on highest price
        new_stop = self.highest_price * (1 - self.trail_percentage / 100)

        # Stop can only move up, never down
        if new_stop > self.current_stop:
            self.current_stop = new_stop

        # Check if stop hit
        stop_hit = new_price <= self.current_stop

        # Calculate metrics
        total_gain = ((new_price - self.entry_price) / self.entry_price) * 100
        protected_gain = ((self.current_stop - self.entry_price) / self.entry_price) * 100
        distance_to_stop = ((new_price - self.current_stop) / new_price) * 100

        # Display
        print(f"\n📊 Price: ${new_price:.6f} ({total_gain:+.2f}%)")
        print(f"   Highest: ${self.highest_price:.6f}")
        print(f"   Stop: ${self.current_stop:.6f}")
        print(f"   Protected Gain: {protected_gain:+.2f}%")

        if stop_hit:
            print(f"\n   🚨 TRAILING STOP HIT! SELL NOW!")
            print(f"   You're exiting with {protected_gain:+.2f}% gain/loss")
            return 'SELL'
        else:
            print(f"   ✅ Safe - {distance_to_stop:.1f}% above stop")
            return 'HOLD'


if __name__ == "__main__":
    print("="*70)
    print("STOP LOSS CALCULATOR EXAMPLES")
    print("="*70)

    calc = StopLossCalculator()

    # Example 1: Fixed percentage
    print("\n" + "="*70)
    print("EXAMPLE 1: Fixed Percentage Stop Loss")
    print("="*70)
    calc.fixed_percentage_stop(entry_price=0.50, stop_percentage=10)

    # Example 2: Fixed dollar
    print("\n" + "="*70)
    print("EXAMPLE 2: Fixed Dollar Stop Loss")
    print("="*70)
    calc.fixed_dollar_stop(entry_price=0.50, num_coins=400, max_loss_dollars=20)

    # Example 3: Trailing stop
    print("\n" + "="*70)
    print("EXAMPLE 3: Trailing Stop Loss (Price Going Up!)")
    print("="*70)
    print("\nYou bought at $0.50...")
    calc.trailing_stop_loss(entry_price=0.50, current_price=0.50, trail_percentage=10)

    print("\n--- Price goes to $0.75 (50% profit!) ---")
    calc.trailing_stop_loss(entry_price=0.50, current_price=0.75, trail_percentage=10)

    print("\n--- Price goes to $1.00 (100% profit!!) ---")
    calc.trailing_stop_loss(entry_price=0.50, current_price=1.00, trail_percentage=10)

    # Example 4: Trailing Stop Tracker
    print("\n" + "="*70)
    print("EXAMPLE 4: Trailing Stop Tracker (Automatic Updates)")
    print("="*70)

    tracker = TrailingStopTracker(entry_price=0.50, trail_percentage=15)

    print("\n--- Price updates ---")
    tracker.update(0.60)  # Up 20%
    tracker.update(0.80)  # Up 60%
    tracker.update(0.90)  # Up 80%
    tracker.update(0.85)  # Down a bit
    tracker.update(0.80)  # Down more
    result = tracker.update(0.75)  # Should hit stop!

    # Example 5: Volatility adjusted
    print("\n" + "="*70)
    print("EXAMPLE 5: Volatility-Adjusted Stop Loss")
    print("="*70)
    print("\nStable coin (5% daily volatility):")
    calc.volatility_adjusted_stop(entry_price=1.00, average_daily_volatility_pct=5)

    print("\nCrazy memecoin (30% daily volatility):")
    calc.volatility_adjusted_stop(entry_price=0.001, average_daily_volatility_pct=30)

    # Summary
    print("\n" + "🎓"*35)
    print("WHICH STOP LOSS SHOULD YOU USE?")
    print("🎓"*35)
    print("""
🔰 BEGINNERS:
   → Fixed Percentage Stop (10-15%)
   → Simple, effective, easy to understand

💰 WANT TO LOCK IN PROFITS:
   → Trailing Stop Loss (10-15% trail)
   → Follows price up, protects gains

📊 KNOW TECHNICAL ANALYSIS:
   → Support Level Stops
   → Based on chart patterns

⚡ TRADING VOLATILE MEMECOINS:
   → Volatility-Adjusted Stops (15-20%)
   → Wider stops prevent false exits

⏰ PUMP & DUMP COINS:
   → Time-Based Exits (4-24 hours)
   → Don't hold bags forever!

💎 PRO TIP:
   You can use MULTIPLE types together!
   Example: 15% trailing stop + 24 hour time limit

   The key is: ALWAYS HAVE A STOP LOSS!
   Even a bad stop loss plan beats no plan at all.
    """)
    print("🎓"*35 + "\n")
