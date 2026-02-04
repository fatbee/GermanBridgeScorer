# 🎴 German Bridge Scorer - Features

## ✨ New Features Added

### 1. **Player Management System** 👥

You can now manage a pool of players before starting a game:

```python
scorer = GermanBridgeScorer()

# Add players to the pool
scorer.add_player("Alice")
scorer.add_player("Bob")
scorer.add_player("Carol")
scorer.add_player("Dave")

# View all players
players = scorer.get_players()  # Returns: ['Alice', 'Bob', 'Carol', 'Dave']

# Remove a player
scorer.remove_player("Dave")
```

**Benefits:**
- Build a roster of regular players
- Easily select 4 players from your pool for each game
- Reuse player names across multiple games

---

### 2. **Custom Number of Cards Per Round** 🃏

You can now specify a custom number of cards for each round instead of following the strict 1-13 pattern:

```python
# Record a round with custom number of cards
scorer.record_round(
    bids={'N': 2, 'E': 1, 'S': 1, 'W': 1},
    tricks_won={'N': 3, 'E': 1, 'S': 0, 'W': 1},
    num_cards=5,  # Custom: 5 cards this round
    trump_suit='♠'
)
```

**Use Cases:**
- Play shorter games (e.g., only 5 rounds instead of 13)
- Practice specific scenarios (e.g., always play with 7 cards)
- Customize difficulty (start with more cards)
- Skip rounds if needed

---

## 📋 Complete API Reference

### Class: `GermanBridgeScorer`

#### Player Management Methods

**`add_player(name)`**
- Adds a player to the player pool
- Returns: `True` if added, `False` if already exists

**`get_players()`**
- Returns: List of all player names in the pool

**`remove_player(name)`**
- Removes a player from the pool
- Returns: `True` if removed, `False` if not found

#### Game Management Methods

**`start_new_game(player_names)`**
- Starts a new game with 4 players
- Parameters:
  - `player_names`: List of 4 names `[N, E, S, W]`
- Returns: `True` on success

**`validate_bids(num_cards, bids)`**
- Validates that total bids ≠ number of cards
- Parameters:
  - `num_cards`: Number of cards in the round
  - `bids`: Dict like `{'N': 1, 'E': 0, 'S': 0, 'W': 0}`
- Returns: `(valid, message)` tuple

**`record_round(bids, tricks_won, num_cards=None, trump_suit=None)`**
- Records a round result
- Parameters:
  - `bids`: Dict of bids for each position
  - `tricks_won`: Dict of tricks won by each position
  - `num_cards`: Number of cards (optional, defaults to current round number)
  - `trump_suit`: Trump suit string (optional)
- Returns: Dict of scores for each position

**`get_current_scores()`**
- Returns: DataFrame with current game standings

**`get_round_history()`**
- Returns: DataFrame with detailed round-by-round history

**`finish_game()`**
- Finishes and archives the current game
- Returns: DataFrame with final scores

---

## 🎮 Interactive CLI Features

When you run `python german_bridge_scorer.py`, you get:

### 1. **Player Pool Management**
```
👥 PLAYER MANAGEMENT
Current players: None

Options:
  1. Add player
  2. Remove player
  3. Start game (need exactly 4 players)

Choice (1-3): 1
Enter player name: Alice
✓ Added Alice
```

### 2. **Player Selection**
```
👥 Select 4 players for this game (N, E, S, W positions):
Available: Alice, Bob, Carol, Dave, Eve

  North: Alice
  East: Bob
  South: Carol
  West: Dave
```

### 3. **Custom Round Count**
```
How many rounds to play? (1-13, default 13): 5
```

### 4. **Custom Cards Per Round**
```
📍 ROUND 1
Number of cards this round (default 1): 3
Playing with 3 card(s) per player
```

### 5. **Automatic Validation**
```
🎯 BIDDING (Total bids must NOT equal 3)
  N (Alice) bids: 1
  E (Bob) bids: 1
  S (Carol) bids: 1
  W (Dave) bids: 0

✓ Bids: N=1, E=1, S=1, W=0 (Total: 3)
❌ Invalid! Total bids (3) cannot equal cards in round (3)
Please re-enter bids:
```

### 6. **Auto-Calculate Last Player**
```
🃏 PLAYING - Record tricks won
  N (Alice) won: 2
  E (Bob) won: 1
  S (Carol) won: 0
  W (Dave) won: 0 (auto-calculated)
```

---

## 📊 Example Usage

### Quick Game Setup

```python
from german_bridge_scorer import GermanBridgeScorer

# Create scorer
scorer = GermanBridgeScorer()

# Add players
for name in ["Alice", "Bob", "Carol", "Dave"]:
    scorer.add_player(name)

# Start game
scorer.start_new_game(["Alice", "Bob", "Carol", "Dave"])

# Play a round with 3 cards
scorer.record_round(
    bids={'N': 2, 'E': 0, 'S': 0, 'W': 0},
    tricks_won={'N': 2, 'E': 1, 'S': 0, 'W': 0},
    num_cards=3,
    trump_suit='♥'
)

# View scores
print(scorer.get_current_scores())
```

---

## 🎯 Scoring Rules (Unchanged)

- **Made Contract**: Score = (tricks won)² + 10
- **Failed Contract**: Score = -(difference)²
- **Bid Validation**: Total bids must NOT equal number of cards

### Examples:
- Bid 2, Won 2: Score = 2² + 10 = **14 points** ✓
- Bid 3, Won 1: Score = -(3-1)² = **-4 points** ✗
- Bid 0, Won 0: Score = 0² + 10 = **10 points** ✓

---

**Enjoy your enhanced German Bridge experience! 🎉**

