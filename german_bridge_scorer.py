#!/usr/bin/env python3
"""
German Bridge Scorer - Command Line Version
德國橋牌計分器

German Bridge is a trick-taking game with flexible player count.
Traditional: 4 players, 13 rounds (1 card → 13 cards)
Flexible: 2-8 players, customizable rounds
"""

import pandas as pd
from datetime import datetime
import random


class GermanBridgeScorer:
    """German Bridge Scoring System (德國橋牌計分系統)"""

    # Card suits for trump
    SUITS = ['♠', '♥', '♦', '♣']
    SUIT_NAMES = {
        '♠': 'Spades (黑桃)',
        '♥': 'Hearts (紅心)',
        '♦': 'Diamonds (方塊)',
        '♣': 'Clubs (梅花)'
    }

    def __init__(self):
        self.current_game = None
        self.completed_games = []
        self.player_pool = []  # Pool of all players ever added

    def add_player(self, name):
        """
        Add a player to the player pool
        Returns True if added, False if already exists
        """
        if name not in self.player_pool:
            self.player_pool.append(name)
            return True
        return False

    def get_players(self):
        """Get list of all players in the pool"""
        return self.player_pool.copy()

    def remove_player(self, name):
        """Remove a player from the pool"""
        if name in self.player_pool:
            self.player_pool.remove(name)
            return True
        return False

    def random_trump(self):
        """Generate a random trump suit"""
        return random.choice(self.SUITS)

    def get_trump_name(self, suit):
        """Get the full name of a trump suit"""
        return self.SUIT_NAMES.get(suit, suit)

    def start_new_game(self, player_names):
        """
        Start a new game with any number of players (2-8 recommended)
        player_names: list of player names
        """
        num_players = len(player_names)
        if num_players < 2:
            raise ValueError("Need at least 2 players")
        if num_players > 8:
            raise ValueError("Maximum 8 players supported")

        # Create player positions dynamically
        # For 4 players: N, E, S, W
        # For others: P1, P2, P3, etc.
        if num_players == 4:
            positions = ['N', 'E', 'S', 'W']
        else:
            positions = [f'P{i+1}' for i in range(num_players)]

        self.current_game = {
            'players': {
                pos: {'name': player_names[i], 'total_score': 0, 'rounds': []}
                for i, pos in enumerate(positions)
            },
            'positions': positions,
            'num_players': num_players,
            'current_round': 1,
            'started_at': datetime.now()
        }
        return True

    def validate_bids(self, num_cards, bids):
        """
        Validate that total bids do not equal the number of cards
        num_cards: number of cards in this round
        bids: dict like {'N': 1, 'E': 0, 'S': 0, 'W': 0}
        """
        total_bids = sum(bids.values())
        if total_bids == num_cards:
            return False, f"Invalid! Total bids ({total_bids}) cannot equal cards in round ({num_cards})"
        return True, "Valid bids"

    def record_round(self, bids, tricks_won, num_cards=None, trump_suit=None):
        """
        Record a round result
        bids: dict like {'P1': 1, 'P2': 0, ...} or {'N': 1, 'E': 0, 'S': 0, 'W': 0}
        tricks_won: dict like {'P1': 1, 'P2': 0, ...}
        num_cards: number of cards in this round (if None, uses current_round number)
        trump_suit: optional, the trump suit for this round (if None, random trump is generated)
        """
        if not self.current_game:
            raise ValueError("No game in progress. Call start_new_game() first")

        round_num = self.current_game['current_round']
        positions = self.current_game['positions']

        # Use num_cards if provided, otherwise use round number
        if num_cards is None:
            num_cards = round_num

        # Generate random trump if not provided
        if trump_suit is None:
            trump_suit = self.random_trump()

        # Validate bids
        valid, msg = self.validate_bids(num_cards, bids)
        if not valid:
            raise ValueError(msg)

        # Validate tricks won
        if sum(tricks_won.values()) != num_cards:
            raise ValueError(f"Total tricks won must equal {num_cards}")

        # Calculate scores for each player
        round_scores = {}
        for position in positions:
            bid = bids[position]
            won = tricks_won[position]

            if won == bid:
                # Made contract: score = (tricks)² + 10
                score = (won ** 2) + 10
            else:
                # Failed contract: score = -(difference)²
                difference = abs(won - bid)
                score = -(difference ** 2)

            round_scores[position] = score

            # Update player data
            player = self.current_game['players'][position]
            player['total_score'] += score
            player['rounds'].append({
                'round': round_num,
                'num_cards': num_cards,
                'bid': bid,
                'won': won,
                'score': score,
                'trump': trump_suit
            })

        # Move to next round
        self.current_game['current_round'] += 1

        return round_scores, trump_suit

    def get_current_scores(self):
        """Get current game scores (ordered by position)"""
        if not self.current_game:
            return None

        scores = []
        positions = self.current_game['positions']
        for position in positions:
            player = self.current_game['players'][position]
            scores.append({
                'Position': position,
                'Name': player['name'],
                'Total Score': player['total_score'],
                'Rounds Played': len(player['rounds'])
            })

        df = pd.DataFrame(scores)
        # Keep position order (no sorting by score)
        return df

    def get_round_history(self):
        """Get detailed round history for current game"""
        if not self.current_game:
            return None

        history = []
        positions = self.current_game['positions']
        for position in positions:
            player = self.current_game['players'][position]
            for round_data in player['rounds']:
                history.append({
                    'Round': round_data['round'],
                    'Cards': round_data.get('num_cards', round_data['round']),
                    'Position': position,
                    'Name': player['name'],
                    'Bid': round_data['bid'],
                    'Won': round_data['won'],
                    'Score': round_data['score'],
                    'Trump': round_data.get('trump', 'N/A')
                })

        df = pd.DataFrame(history)
        if not df.empty:
            df = df.sort_values(['Round', 'Position'])
        return df

    def finish_game(self):
        """Finish current game and archive it"""
        if not self.current_game:
            return None

        self.current_game['finished_at'] = datetime.now()
        self.completed_games.append(self.current_game)

        # Get final scores (sorted by score for final ranking)
        final_scores = self.get_current_scores()
        final_scores = final_scores.sort_values('Total Score', ascending=False)

        self.current_game = None
        return final_scores


def main():
    """Command line interface for German Bridge"""
    scorer = GermanBridgeScorer()

    print("🎴 德國橋牌計分器 German Bridge Scorer 🎴")
    print("=" * 60)
    print("Flexible player count (2-8 players)")
    print("Scoring: Made = (tricks)² + 10, Failed = -(diff)²")
    print("Trump suits: ♠ ♥ ♦ ♣")
    print("=" * 60)

    # Player management
    print("\n👥 PLAYER MANAGEMENT")
    print("Add players to the pool (minimum 2 players)")

    while True:
        print(f"\nCurrent players: {', '.join(scorer.get_players()) if scorer.get_players() else 'None'}")
        print("\nOptions:")
        print("  1. Add player")
        print("  2. Remove player")
        print("  3. Start game (need at least 2 players)")

        choice = input("\nChoice (1-3): ").strip()

        if choice == '1':
            name = input("Enter player name: ").strip()
            if name:
                if scorer.add_player(name):
                    print(f"✓ Added {name}")
                else:
                    print(f"⚠ {name} already exists")
            else:
                print("⚠ Name cannot be empty")

        elif choice == '2':
            name = input("Enter player name to remove: ").strip()
            if scorer.remove_player(name):
                print(f"✓ Removed {name}")
            else:
                print(f"⚠ {name} not found")

        elif choice == '3':
            if len(scorer.get_players()) < 2:
                print(f"⚠ Need at least 2 players. You have {len(scorer.get_players())}")
                continue
            break
        else:
            print("⚠ Invalid choice")

    # Select players for the game
    available_players = scorer.get_players()

    # Ask how many players
    while True:
        try:
            num_players_input = input(f"\nHow many players for this game? (2-{min(8, len(available_players))}, default 4): ").strip()
            num_players = int(num_players_input) if num_players_input else 4
            if 2 <= num_players <= min(8, len(available_players)):
                break
            else:
                print(f"⚠ Must be between 2 and {min(8, len(available_players))}")
        except ValueError:
            print("⚠ Please enter a number")

    print(f"\n👥 Select {num_players} players for this game:")
    print(f"Available: {', '.join(available_players)}")

    players = []
    for i in range(num_players):
        while True:
            name = input(f"  Player {i+1}: ").strip()
            if not name:
                print("    ⚠ Name cannot be empty")
            elif name not in available_players:
                print(f"    ⚠ {name} not in player pool. Available: {', '.join(available_players)}")
            elif name in players:
                print(f"    ⚠ {name} already selected")
            else:
                players.append(name)
                break

    scorer.start_new_game(players)

    # Show positions
    if num_players == 4:
        positions = ['N', 'E', 'S', 'W']
        print(f"\n✓ Game started with:")
        for pos, name in zip(positions, players):
            print(f"  {pos}: {name}")
    else:
        print(f"\n✓ Game started with {num_players} players:")
        for i, name in enumerate(players, 1):
            print(f"  P{i}: {name}")

    # Ask for number of rounds
    while True:
        try:
            num_rounds = int(input("\nHow many rounds to play? (1-13, default 13): ").strip() or "13")
            if 1 <= num_rounds <= 13:
                break
            else:
                print("⚠ Must be between 1 and 13")
        except ValueError:
            print("⚠ Please enter a number")

    # Play rounds
    for round_num in range(1, num_rounds + 1):
        print("\n" + "=" * 60)
        print(f"📍 ROUND {round_num}")
        print("=" * 60)

        # Get number of cards for this round
        while True:
            try:
                default_cards = round_num
                num_cards_input = input(f"Number of cards this round (default {default_cards}): ").strip()
                num_cards = int(num_cards_input) if num_cards_input else default_cards
                if num_cards > 0:
                    break
                else:
                    print("⚠ Must be positive")
            except ValueError:
                print("⚠ Please enter a number")

        print(f"Playing with {num_cards} card(s) per player")

        # Get trump suit (optional - will be random if not provided)
        trump = input("Trump suit (♠/♥/♦/♣ or press Enter for random): ").strip()
        if not trump:
            trump = None

        # Get positions from current game
        positions = scorer.current_game['positions']

        # Bidding phase
        print(f"\n🎯 BIDDING (Total bids must NOT equal {num_cards})")
        bids = {}
        for position, name in zip(positions, players):
            while True:
                try:
                    bid = int(input(f"  {position} ({name}) bids: "))
                    if 0 <= bid <= num_cards:
                        bids[position] = bid
                        break
                    else:
                        print(f"    ⚠ Bid must be between 0 and {num_cards}")
                except ValueError:
                    print("    ⚠ Please enter a number")

        # Validate bids
        valid, msg = scorer.validate_bids(num_cards, bids)
        if not valid:
            print(f"\n❌ {msg}")
            print("Please re-enter bids:")
            # Re-do bidding
            for position, name in zip(positions, players):
                while True:
                    try:
                        bid = int(input(f"  {position} ({name}) bids: "))
                        if 0 <= bid <= num_cards:
                            bids[position] = bid
                            break
                        else:
                            print(f"    ⚠ Bid must be between 0 and {num_cards}")
                    except ValueError:
                        print("    ⚠ Please enter a number")

            valid, msg = scorer.validate_bids(num_cards, bids)
            if not valid:
                print(f"\n❌ Still invalid! Using default bids.")
                # Set default valid bids
                bids = {pos: (num_cards - 1 if i == 0 else 0) for i, pos in enumerate(positions)}

        # Display bids
        bids_str = ", ".join([f"{pos}={bids[pos]}" for pos in positions])
        print(f"\n✓ Bids: {bids_str} (Total: {sum(bids.values())})")

        # Playing phase
        print(f"\n🃏 PLAYING - Record tricks won")
        tricks_won = {}
        total_tricks = 0

        for i, (position, name) in enumerate(zip(positions, players)):
            if i == len(positions) - 1:  # Last player
                # Auto-calculate to ensure total equals num_cards
                tricks_won[position] = num_cards - total_tricks
                print(f"  {position} ({name}) won: {tricks_won[position]} (auto-calculated)")
            else:
                while True:
                    try:
                        won = int(input(f"  {position} ({name}) won: "))
                        if 0 <= won <= num_cards:
                            tricks_won[position] = won
                            total_tricks += won
                            break
                        else:
                            print(f"    ⚠ Must be between 0 and {num_cards}")
                    except ValueError:
                        print("    ⚠ Please enter a number")

        # Record round
        try:
            round_scores, trump_used = scorer.record_round(bids, tricks_won, num_cards, trump)

            # Display trump
            if trump_used:
                trump_name = scorer.get_trump_name(trump_used)
                print(f"\n🎴 Trump: {trump_used} {trump_name}")

            # Display results
            print(f"\n📊 ROUND {round_num} RESULTS:")
            for position, name in zip(positions, players):
                bid = bids[position]
                won = tricks_won[position]
                score = round_scores[position]
                status = "✓" if won == bid else "✗"
                print(f"  {status} {position} ({name}): Bid {bid}, Won {won} → {score:+d} points")

            # Show current standings
            print(f"\n🏆 CURRENT STANDINGS:")
            standings = scorer.get_current_scores()
            print(standings.to_string(index=False))

        except Exception as e:
            print(f"\n❌ Error recording round: {e}")
            break

    # Game finished
    print("\n" + "=" * 60)
    print("🎉 GAME FINISHED! 🎉")
    print("=" * 60)

    final_scores = scorer.finish_game()
    if final_scores is not None:
        print("\n🏆 FINAL SCORES (by points):")
        print(final_scores.to_string(index=False))

        # Winner is first row (already sorted by score)
        winner = final_scores.iloc[0]
        print(f"\n👑 WINNER: {winner['Name']} ({winner['Position']}) with {winner['Total Score']} points!")

    # Ask if want to see detailed history
    show_history = input("\nShow detailed round history? (y/n): ").strip().lower()
    if show_history == 'y':
        history = scorer.get_round_history()
        if history is not None:
            print("\n📜 ROUND HISTORY:")
            print(history.to_string(index=False))


if __name__ == "__main__":
    main()

