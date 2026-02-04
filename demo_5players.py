#!/usr/bin/env python3
"""
Demo: 5-Player German Bridge Game
10 cards per round, 5 rounds total
"""

from german_bridge_scorer import GermanBridgeScorer


def main():
    print("🎴 德國橋牌計分器 - 5 Player Demo 🎴")
    print("=" * 70)
    print("5 players, 5 rounds, 10 cards per round")
    print("=" * 70)

    # Create scorer
    scorer = GermanBridgeScorer()

    # Add 5 players
    players = ["Alice", "Bob", "Carol", "Dave", "Eve"]
    print("\n👥 Adding players:")
    for name in players:
        scorer.add_player(name)
        print(f"  ✓ {name}")

    # Start game
    scorer.start_new_game(players)
    print("\n✓ Started 5-player game:")
    for i, name in enumerate(players, 1):
        print(f"  P{i}: {name}")

    # Play 5 rounds with 10 cards each
    demo_rounds = [
        # Round 1
        {
            'bids': {'P1': 3, 'P2': 2, 'P3': 2, 'P4': 1, 'P5': 1},  # Total = 9 (valid, not 10)
            'tricks': {'P1': 3, 'P2': 2, 'P3': 2, 'P4': 2, 'P5': 1}
        },
        # Round 2
        {
            'bids': {'P1': 2, 'P2': 2, 'P3': 2, 'P4': 2, 'P5': 1},  # Total = 9 (valid)
            'tricks': {'P1': 2, 'P2': 3, 'P3': 2, 'P4': 1, 'P5': 2}
        },
        # Round 3
        {
            'bids': {'P1': 4, 'P2': 2, 'P3': 1, 'P4': 1, 'P5': 1},  # Total = 9 (valid)
            'tricks': {'P1': 4, 'P2': 2, 'P3': 1, 'P4': 2, 'P5': 1}
        },
        # Round 4
        {
            'bids': {'P1': 3, 'P2': 3, 'P3': 2, 'P4': 1, 'P5': 0},  # Total = 9 (valid)
            'tricks': {'P1': 3, 'P2': 2, 'P3': 2, 'P4': 2, 'P5': 1}
        },
        # Round 5
        {
            'bids': {'P1': 2, 'P2': 2, 'P3': 2, 'P4': 2, 'P5': 3},  # Total = 11 (valid)
            'tricks': {'P1': 2, 'P2': 2, 'P3': 2, 'P4': 1, 'P5': 3}
        }
    ]

    # Play rounds
    for round_num, round_data in enumerate(demo_rounds, 1):
        print(f"\n{'=' * 70}")
        print(f"📍 ROUND {round_num} - 10 cards per player")
        print(f"{'=' * 70}")

        bids = round_data['bids']
        tricks = round_data['tricks']

        # Show bids
        bids_str = ", ".join([f"{pos}={bids[pos]}" for pos in ['P1', 'P2', 'P3', 'P4', 'P5']])
        print(f"\n🎯 Bids: {bids_str}")
        print(f"   Total bids: {sum(bids.values())} (must NOT equal 10)")

        # Validate
        valid, msg = scorer.validate_bids(10, bids)
        if not valid:
            print(f"   ❌ {msg}")
            continue
        else:
            print(f"   ✓ Valid bids")

        # Show tricks
        tricks_str = ", ".join([f"{pos}={tricks[pos]}" for pos in ['P1', 'P2', 'P3', 'P4', 'P5']])
        print(f"\n🃏 Tricks won: {tricks_str}")
        print(f"   Total tricks: {sum(tricks.values())}")

        # Record round (with random trump)
        try:
            round_scores, trump = scorer.record_round(bids, tricks, num_cards=10, trump_suit=None)

            # Show trump
            trump_name = scorer.get_trump_name(trump)
            print(f"\n🎴 Random Trump: {trump} {trump_name}")

            # Show results
            print(f"\n📊 Round {round_num} Results:")
            for pos, name in zip(['P1', 'P2', 'P3', 'P4', 'P5'], players):
                bid = bids[pos]
                won = tricks[pos]
                score = round_scores[pos]

                if won == bid:
                    status = "✓"
                    calc = f"({won}² + 10 = {score})"
                else:
                    status = "✗"
                    diff = abs(won - bid)
                    calc = f"(-{diff}² = {score})"

                print(f"  {status} {pos} {name:8s}: Bid {bid:2d}, Won {won:2d} → {score:+4d} {calc}")

            # Show standings
            print(f"\n🏆 Current Standings after Round {round_num}:")
            standings = scorer.get_current_scores()
            for _, row in standings.iterrows():
                print(f"  {row['Position']} {row['Name']:8s} {row['Total Score']:+5d} points")

        except Exception as e:
            print(f"❌ Error: {e}")
            break

    # Finish game
    print("\n" + "=" * 70)
    print("🎉 GAME FINISHED! 🎉")
    print("=" * 70)

    final_scores = scorer.finish_game()
    if final_scores is not None:
        print("\n🏆 FINAL SCORES (by points):")
        print(final_scores.to_string(index=False))

        # Winner is first row (already sorted by score)
        winner = final_scores.iloc[0]
        print(f"\n👑 WINNER: {winner['Name']} (Position {winner['Position']}) with {winner['Total Score']} points!")

    # Show history
    print("\n" + "=" * 70)
    print("📜 DETAILED ROUND HISTORY")
    print("=" * 70)
    history = scorer.get_round_history()
    if history is not None:
        print(history.to_string(index=False))

    print("\n" + "=" * 70)
    print("✨ 5-Player Demo Complete! ✨")
    print("=" * 70)


if __name__ == "__main__":
    main()

