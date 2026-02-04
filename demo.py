#!/usr/bin/env python3
"""
Demo script showing how to use the German Bridge Scorer
德國橋牌計分器示範
"""

from german_bridge_scorer import GermanBridgeScorer


def run_demo():
    """Run a demonstration of the scorer"""
    print("🎴 德國橋牌計分器 German Bridge Scorer - Demo 🎴")
    print("=" * 70)
    print("Demonstrating a simplified 5-round game")
    print("=" * 70)

    # Create scorer instance
    scorer = GermanBridgeScorer()

    # Add players to pool
    print("\n👥 Adding players to pool:")
    player_names = ["陳小明 (Alice)", "馬小玲 (Bob)", "朱波波 (Carol)", "梁東東 (Dave)"]
    for name in player_names:
        scorer.add_player(name)
        print(f"  ✓ Added {name}")

    # Start a new game with 4 players
    print("\n👥 Starting game with 4 players:")
    players = player_names
    scorer.start_new_game(players)
    print(f"  N: {players[0]}")
    print(f"  E: {players[1]}")
    print(f"  S: {players[2]}")
    print(f"  W: {players[3]}")

    # Simulate 5 rounds (instead of 13 for demo purposes)
    demo_rounds = [
        # Round 1: 1 card each
        {
            'round': 1,
            'num_cards': 1,
            'trump': '♠',
            'bids': {'N': 1, 'E': 0, 'S': 0, 'W': 0},  # Total = 1, invalid! Will be 0
            'tricks': {'N': 1, 'E': 0, 'S': 0, 'W': 0}
        },
        # Round 2: 2 cards each
        {
            'round': 2,
            'num_cards': 2,
            'trump': '♥',
            'bids': {'N': 1, 'E': 1, 'S': 0, 'W': 1},  # Total = 3, valid
            'tricks': {'N': 1, 'E': 0, 'S': 1, 'W': 0}
        },
        # Round 3: 3 cards each
        {
            'round': 3,
            'num_cards': 3,
            'trump': '♦',
            'bids': {'N': 2, 'E': 0, 'S': 1, 'W': 1},  # Total = 4, valid
            'tricks': {'N': 2, 'E': 0, 'S': 1, 'W': 0}
        },
        # Round 4: 4 cards each
        {
            'round': 4,
            'num_cards': 4,
            'trump': '♣',
            'bids': {'N': 1, 'E': 1, 'S': 1, 'W': 0},  # Total = 3, valid
            'tricks': {'N': 2, 'E': 1, 'S': 0, 'W': 1}
        },
        # Round 5: 5 cards each
        {
            'round': 5,
            'num_cards': 5,
            'trump': '♠',
            'bids': {'N': 2, 'E': 1, 'S': 1, 'W': 0},  # Total = 4, valid
            'tricks': {'N': 2, 'E': 1, 'S': 2, 'W': 0}
        }
    ]

    # Play through rounds
    for round_data in demo_rounds:
        round_num = round_data['round']
        num_cards = round_data['num_cards']
        print(f"\n{'=' * 70}")
        print(f"📍 ROUND {round_num} - {num_cards} card(s) per player, Trump: {round_data['trump']}")
        print(f"{'=' * 70}")

        bids = round_data['bids']
        tricks = round_data['tricks']

        # Show bids
        print(f"\n🎯 Bids: N={bids['N']}, E={bids['E']}, S={bids['S']}, W={bids['W']}")
        print(f"   Total bids: {sum(bids.values())} (must NOT equal {num_cards})")

        # Validate
        valid, msg = scorer.validate_bids(num_cards, bids)
        if not valid:
            print(f"   ⚠️  {msg}")
            # Adjust bids for demo
            if bids['N'] > 0:
                bids['N'] -= 1
            else:
                bids['E'] += 1
            print(f"   Adjusted to: N={bids['N']}, E={bids['E']}, S={bids['S']}, W={bids['W']}")

        # Show tricks won
        print(f"\n🃏 Tricks won: N={tricks['N']}, E={tricks['E']}, S={tricks['S']}, W={tricks['W']}")

        # Record round
        try:
            round_scores, trump_used = scorer.record_round(bids, tricks, num_cards, round_data['trump'])

            # Show trump
            trump_name = scorer.get_trump_name(trump_used)
            print(f"   🎴 Trump: {trump_used} {trump_name}")

            # Show results
            print(f"\n📊 Results:")
            for pos, name in zip(['N', 'E', 'S', 'W'], players):
                bid = bids[pos]
                won = tricks[pos]
                score = round_scores[pos]

                if won == bid:
                    status = "✓ Made"
                    calc = f"({won}² + 10 = {score})"
                else:
                    status = "✗ Failed"
                    diff = abs(won - bid)
                    calc = f"(-{diff}² = {score})"

                print(f"  {status} {pos} ({name}): Bid {bid}, Won {won} → {score:+4d} {calc}")

        except Exception as e:
            print(f"❌ Error: {e}")
            break

        # Show current standings
        print(f"\n🏆 Current Standings:")
        standings = scorer.get_current_scores()
        for _, row in standings.iterrows():
            print(f"  {row['Position']} {row['Name']:20s} {row['Total Score']:+5d} points")

    # Finish game
    print("\n" + "=" * 70)
    print("🎉 DEMO GAME FINISHED! 🎉")
    print("=" * 70)

    final_scores = scorer.finish_game()
    if final_scores is not None:
        print("\n🏆 FINAL SCORES (by points, after 5 rounds):")
        print(final_scores.to_string(index=False))

        # Winner is first row (already sorted by score)
        winner = final_scores.iloc[0]
        print(f"\n👑 WINNER: {winner['Name']} at position {winner['Position']} with {winner['Total Score']} points!")

    # Show detailed history
    print("\n" + "=" * 70)
    print("📜 DETAILED ROUND HISTORY")
    print("=" * 70)
    history = scorer.get_round_history()
    if history is not None:
        print(history.to_string(index=False))

    print("\n" + "=" * 70)
    print("✨ Demo complete! ✨")
    print("=" * 70)
    print("\nScoring Rules:")
    print("  • Made contract: Score = (tricks won)² + 10")
    print("  • Failed contract: Score = -(difference)²")
    print("  • Total bids must NOT equal number of cards in round")
    print("\nNew Features:")
    print("  • Flexible player count (2-8 players)")
    print("  • Random trump card generation")
    print("  • Custom cards per round")
    print("\nTry the full version:")
    print("  • Command Line: python german_bridge_scorer.py")
    print("  • Google Colab: Upload german_bridge_scorer.ipynb")


def demo_flexible_players():
    """Demo with 3 players and random trump"""
    print("\n\n" + "=" * 70)
    print("🎴 BONUS DEMO: 3-Player Game with Random Trump 🎴")
    print("=" * 70)

    scorer = GermanBridgeScorer()

    # Add 3 players
    players = ["Alice", "Bob", "Carol"]
    for name in players:
        scorer.add_player(name)

    scorer.start_new_game(players)
    print(f"\n✓ Started 3-player game:")
    for i, name in enumerate(players, 1):
        print(f"  P{i}: {name}")

    # Play 2 rounds with random trump
    print("\n📍 ROUND 1 - 2 cards, Random Trump")
    bids = {'P1': 1, 'P2': 0, 'P3': 0}  # Total = 1, valid (not equal to 2)
    tricks = {'P1': 1, 'P2': 1, 'P3': 0}

    round_scores, trump = scorer.record_round(bids, tricks, num_cards=2, trump_suit=None)
    print(f"🎴 Random Trump: {trump} {scorer.get_trump_name(trump)}")
    print(f"📊 Scores: P1={round_scores['P1']:+d}, P2={round_scores['P2']:+d}, P3={round_scores['P3']:+d}")

    print("\n📍 ROUND 2 - 3 cards, Random Trump")
    bids = {'P1': 1, 'P2': 1, 'P3': 0}  # Total = 2, valid (not equal to 3)
    tricks = {'P1': 1, 'P2': 1, 'P3': 1}

    round_scores, trump = scorer.record_round(bids, tricks, num_cards=3, trump_suit=None)
    print(f"🎴 Random Trump: {trump} {scorer.get_trump_name(trump)}")
    print(f"📊 Scores: P1={round_scores['P1']:+d}, P2={round_scores['P2']:+d}, P3={round_scores['P3']:+d}")

    print("\n🏆 Final Standings:")
    print(scorer.get_current_scores().to_string(index=False))

    print("\n✨ 3-player demo complete! ✨")


if __name__ == "__main__":
    run_demo()

    # Run bonus demo
    demo_flexible_players()

