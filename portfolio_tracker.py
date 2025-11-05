"""
PORTFOLIO TRACKER FOR MEMECOINS
================================
Track all your trades in one place and see how you're doing overall.

This helps you:
- See all your positions at once
- Know when to sell (stop losses)
- Calculate your total profit/loss
- Not over-expose yourself to risk
"""

from datetime import datetime
import json


class PortfolioTracker:
    """
    This is like a spreadsheet that tracks all your trades automatically
    """

    def __init__(self, starting_balance):
        """
        Start tracking your portfolio

        Args:
            starting_balance: How much money you start with
        """
        self.starting_balance = starting_balance
        self.cash = starting_balance
        self.positions = {}
        self.trade_history = []

    def open_position(self, coin_name, entry_price, num_coins, stop_loss):
        """
        Record when you BUY a coin

        Args:
            coin_name: Name of coin (e.g., "DOGE")
            entry_price: Price you bought at
            num_coins: How many coins
            stop_loss: Your stop loss price
        """
        if coin_name in self.positions:
            print(f"⚠️  You already have a position in {coin_name}!")
            print(f"   Close it first or choose a different name.")
            return False

        cost = entry_price * num_coins

        if cost > self.cash:
            print(f"❌ Not enough cash!")
            print(f"   Need: ${cost:.2f}")
            print(f"   Have: ${self.cash:.2f}")
            return False

        # Record the position
        self.positions[coin_name] = {
            'entry_price': entry_price,
            'entry_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'num_coins': num_coins,
            'stop_loss': stop_loss,
            'cost': cost
        }

        # Update cash
        self.cash -= cost

        # Record in history
        self.trade_history.append({
            'action': 'BUY',
            'coin': coin_name,
            'price': entry_price,
            'coins': num_coins,
            'cost': cost,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print(f"\n✅ BOUGHT {coin_name}")
        print(f"   Price: ${entry_price:.6f}")
        print(f"   Coins: {num_coins:.2f}")
        print(f"   Total Cost: ${cost:.2f}")
        print(f"   Stop Loss: ${stop_loss:.6f}")
        print(f"   Cash Remaining: ${self.cash:.2f}")

        return True

    def close_position(self, coin_name, exit_price, reason="Manual Exit"):
        """
        Record when you SELL a coin

        Args:
            coin_name: Name of coin
            exit_price: Price you sold at
            reason: Why you sold (e.g., "Stop Loss Hit", "Take Profit")
        """
        if coin_name not in self.positions:
            print(f"❌ You don't have a position in {coin_name}")
            return False

        position = self.positions[coin_name]
        revenue = exit_price * position['num_coins']
        profit_loss = revenue - position['cost']
        profit_loss_pct = (profit_loss / position['cost']) * 100

        # Update cash
        self.cash += revenue

        # Record in history
        self.trade_history.append({
            'action': 'SELL',
            'coin': coin_name,
            'price': exit_price,
            'coins': position['num_coins'],
            'revenue': revenue,
            'profit_loss': profit_loss,
            'reason': reason,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        # Remove position
        del self.positions[coin_name]

        print(f"\n{'🎉' if profit_loss > 0 else '😞'} SOLD {coin_name}")
        print(f"   Exit Price: ${exit_price:.6f}")
        print(f"   Revenue: ${revenue:.2f}")
        print(f"   Profit/Loss: ${profit_loss:.2f} ({profit_loss_pct:+.2f}%)")
        print(f"   Reason: {reason}")
        print(f"   Cash Now: ${self.cash:.2f}")

        return True

    def update_prices(self, price_dict):
        """
        Update prices for all your positions and check stop losses

        Args:
            price_dict: Dictionary like {'DOGE': 0.08, 'SHIB': 0.00001}

        Returns:
            List of coins that hit stop loss
        """
        stop_loss_hits = []

        print(f"\n📊 PRICE UPDATE - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)

        for coin_name, position in list(self.positions.items()):
            if coin_name not in price_dict:
                print(f"⚠️  No price data for {coin_name}")
                continue

            current_price = price_dict[coin_name]
            current_value = current_price * position['num_coins']
            profit_loss = current_value - position['cost']
            profit_loss_pct = (profit_loss / position['cost']) * 100

            # Calculate distance from entry and stop loss
            price_change = ((current_price - position['entry_price']) / position['entry_price']) * 100
            distance_to_stop = ((current_price - position['stop_loss']) / position['stop_loss']) * 100

            # Check if stop loss hit
            stop_hit = current_price <= position['stop_loss']

            # Display
            status_emoji = "🚨" if stop_hit else ("🟢" if profit_loss > 0 else "🔴")

            print(f"\n{status_emoji} {coin_name}")
            print(f"   Entry: ${position['entry_price']:.6f} → Current: ${current_price:.6f} ({price_change:+.2f}%)")
            print(f"   Value: ${current_value:.2f} (Cost: ${position['cost']:.2f})")
            print(f"   P/L: ${profit_loss:.2f} ({profit_loss_pct:+.2f}%)")
            print(f"   Stop Loss: ${position['stop_loss']:.6f}", end="")

            if stop_hit:
                print(f" ⚠️  HIT!")
                stop_loss_hits.append(coin_name)
            else:
                print(f" ({distance_to_stop:+.1f}% away)")

        print("=" * 70)

        if stop_loss_hits:
            print(f"\n🚨 ALERT: {len(stop_loss_hits)} position(s) hit stop loss!")
            print(f"   Sell these NOW: {', '.join(stop_loss_hits)}")

        return stop_loss_hits

    def get_total_portfolio_value(self, current_prices):
        """
        Calculate how much your entire portfolio is worth right now

        Args:
            current_prices: Dictionary of current prices

        Returns:
            Total portfolio value
        """
        position_value = 0

        for coin_name, position in self.positions.items():
            if coin_name in current_prices:
                position_value += current_prices[coin_name] * position['num_coins']
            else:
                # Use cost if no current price
                position_value += position['cost']

        total = self.cash + position_value
        return total

    def get_risk_exposure(self):
        """
        How much of your money is currently at risk?

        This is IMPORTANT! If you have 80% of your money in memecoins,
        you're taking on HUGE risk!

        Recommendation: Never have more than 20-30% in high-risk positions
        """
        total_invested = sum(pos['cost'] for pos in self.positions.values())
        total_portfolio = self.cash + total_invested

        if total_portfolio == 0:
            return 0

        exposure_pct = (total_invested / total_portfolio) * 100

        print(f"\n⚖️  RISK EXPOSURE")
        print(f"   Cash: ${self.cash:.2f}")
        print(f"   In Positions: ${total_invested:.2f}")
        print(f"   Total Portfolio: ${total_portfolio:.2f}")
        print(f"   Exposure: {exposure_pct:.1f}%")

        if exposure_pct > 50:
            print(f"   ⚠️  VERY HIGH RISK! Over 50% exposed!")
        elif exposure_pct > 30:
            print(f"   ⚠️  HIGH RISK! Consider reducing exposure")
        else:
            print(f"   ✅ Reasonable risk level")

        return exposure_pct

    def show_summary(self, current_prices=None):
        """
        Show complete portfolio overview
        """
        print(f"\n" + "="*70)
        print(f"💼 PORTFOLIO SUMMARY")
        print(f"="*70)

        # Calculate values
        if current_prices:
            total_value = self.get_total_portfolio_value(current_prices)
        else:
            # Just use cost basis
            total_value = self.cash + sum(pos['cost'] for pos in self.positions.values())

        total_pl = total_value - self.starting_balance
        total_pl_pct = (total_pl / self.starting_balance) * 100

        # Display
        print(f"\n📈 Account Value")
        print(f"   Starting Balance: ${self.starting_balance:.2f}")
        print(f"   Current Value: ${total_value:.2f}")
        print(f"   Total P/L: ${total_pl:.2f} ({total_pl_pct:+.2f}%)")

        print(f"\n💰 Cash & Positions")
        print(f"   Cash Available: ${self.cash:.2f}")
        print(f"   Active Positions: {len(self.positions)}")

        if self.positions:
            print(f"\n📊 Open Positions:")
            for coin, pos in self.positions.items():
                if current_prices and coin in current_prices:
                    current_value = current_prices[coin] * pos['num_coins']
                    pl = current_value - pos['cost']
                    pl_pct = (pl / pos['cost']) * 100
                    print(f"   • {coin}: ${current_value:.2f} ({pl_pct:+.2f}%)")
                else:
                    print(f"   • {coin}: ${pos['cost']:.2f} (cost basis)")

        print(f"\n📜 Trade History: {len(self.trade_history)} trades")

        if self.trade_history:
            wins = sum(1 for t in self.trade_history if t['action'] == 'SELL' and t.get('profit_loss', 0) > 0)
            losses = sum(1 for t in self.trade_history if t['action'] == 'SELL' and t.get('profit_loss', 0) < 0)
            total_trades = wins + losses

            if total_trades > 0:
                win_rate = (wins / total_trades) * 100
                print(f"   Wins: {wins} | Losses: {losses} | Win Rate: {win_rate:.1f}%")

        print("="*70 + "\n")

    def show_trade_history(self, last_n=10):
        """
        Show your recent trades
        """
        print(f"\n📜 TRADE HISTORY (Last {last_n})")
        print("="*70)

        if not self.trade_history:
            print("No trades yet!")
            return

        for trade in self.trade_history[-last_n:]:
            action_emoji = "📈" if trade['action'] == 'BUY' else "📉"

            print(f"\n{action_emoji} {trade['action']} {trade['coin']} - {trade['date']}")
            print(f"   Price: ${trade['price']:.6f} × {trade['coins']:.2f} coins")

            if trade['action'] == 'BUY':
                print(f"   Cost: ${trade['cost']:.2f}")
            else:
                pl = trade.get('profit_loss', 0)
                pl_emoji = "🎉" if pl > 0 else "😞"
                print(f"   Revenue: ${trade['revenue']:.2f}")
                print(f"   {pl_emoji} P/L: ${pl:.2f}")
                print(f"   Reason: {trade['reason']}")

        print("="*70)

    def save_to_file(self, filename="portfolio.json"):
        """
        Save your portfolio to a file so you don't lose track
        """
        data = {
            'starting_balance': self.starting_balance,
            'cash': self.cash,
            'positions': self.positions,
            'trade_history': self.trade_history
        }

        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"✅ Portfolio saved to {filename}")

    def load_from_file(self, filename="portfolio.json"):
        """
        Load a saved portfolio
        """
        try:
            with open(filename, 'r') as f:
                data = json.load(f)

            self.starting_balance = data['starting_balance']
            self.cash = data['cash']
            self.positions = data['positions']
            self.trade_history = data['trade_history']

            print(f"✅ Portfolio loaded from {filename}")
            return True
        except FileNotFoundError:
            print(f"❌ File {filename} not found")
            return False


if __name__ == "__main__":
    print("="*70)
    print("PORTFOLIO TRACKER EXAMPLE")
    print("="*70)

    # Create tracker
    tracker = PortfolioTracker(starting_balance=1000)

    # Open some positions
    tracker.open_position("DOGE", entry_price=0.08, num_coins=1000, stop_loss=0.072)
    tracker.open_position("PEPE", entry_price=0.000001, num_coins=10000000, stop_loss=0.0000009)

    # Check risk exposure
    tracker.get_risk_exposure()

    # Simulate price update
    print("\n\n--- TIME PASSES: Prices change ---")
    current_prices = {
        'DOGE': 0.085,  # Up 6.25%
        'PEPE': 0.0000008  # Down 20% - STOP LOSS HIT!
    }

    stop_hits = tracker.update_prices(current_prices)

    # Close positions that hit stop loss
    for coin in stop_hits:
        tracker.close_position(coin, current_prices[coin], reason="Stop Loss Hit")

    # Show summary
    tracker.show_summary(current_prices)

    # Show trade history
    tracker.show_trade_history()

    print("\n" + "💡"*35)
    print("KEY TAKEAWAYS:")
    print("💡"*35)
    print("""
✅ Track ALL your positions in one place
✅ Monitor stop losses automatically
✅ See your overall profit/loss
✅ Know your risk exposure
✅ Keep history of all trades (learn from mistakes!)

The tracker doesn't make trades for you - but it helps you
make INFORMED decisions and stick to your rules!
    """)
    print("💡"*35 + "\n")
