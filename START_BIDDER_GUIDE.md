# 👉 Start Bidder Rotation Guide

## ✅ Start Bidder Now Indicated!

The app now shows **who starts bidding** each round, with automatic rotation!

---

## 🔄 How It Works

### Rotation Pattern:
- **Round 1**: P1 starts bidding
- **Round 2**: P2 starts bidding
- **Round 3**: P3 starts bidding
- **Round 4**: P4 starts bidding
- **Round 5**: P1 starts bidding (back to start)
- **Round 6**: P2 starts bidding
- And so on...

### Visual Indicator:
```
👉 Start Bidder: P3 (Carol)
```

This appears in a **yellow box** above the bid inputs in the Play tab.

---

## 📱 Example Game (5 Players)

### Players:
- P1: Alice
- P2: Bob
- P3: Carol
- P4: Dave
- P5: Eve

### Round-by-Round:

**Round 1:**
```
👉 Start Bidder: P1 (Alice)
```
Alice bids first, then Bob, Carol, Dave, Eve

**Round 2:**
```
👉 Start Bidder: P2 (Bob)
```
Bob bids first, then Carol, Dave, Eve, Alice

**Round 3:**
```
👉 Start Bidder: P3 (Carol)
```
Carol bids first, then Dave, Eve, Alice, Bob

**Round 4:**
```
👉 Start Bidder: P4 (Dave)
```
Dave bids first, then Eve, Alice, Bob, Carol

**Round 5:**
```
👉 Start Bidder: P5 (Eve)
```
Eve bids first, then Alice, Bob, Carol, Dave

**Round 6:**
```
👉 Start Bidder: P1 (Alice)
```
Back to Alice! The cycle repeats.

---

## 🎮 Example Game (4 Players)

### Players:
- N: Alice
- E: Bob
- S: Carol
- W: Dave

### Round-by-Round:

**Round 1:**
```
👉 Start Bidder: N (Alice)
```

**Round 2:**
```
👉 Start Bidder: E (Bob)
```

**Round 3:**
```
👉 Start Bidder: S (Carol)
```

**Round 4:**
```
👉 Start Bidder: W (Dave)
```

**Round 5:**
```
👉 Start Bidder: N (Alice)
```
Cycle repeats!

---

## 🎯 Where to See It

### Location:
**Play Tab** → **Step 2: Enter Bids**

### Appearance:
- Yellow background box
- Bold text
- Shows position and name
- Example: `👉 Start Bidder: P3 (Carol)`

### Updates:
- Automatically updates after each round
- Rotates to next player
- Wraps around to P1 after last player

---

## 💡 Why This Matters

### Fair Play:
- Each player gets equal opportunity to bid first
- Rotation ensures fairness
- No player has advantage

### Game Rules:
- In many trick-taking games, the start bidder rotates
- This follows standard German Bridge convention
- Keeps game balanced

### Clarity:
- Players know who bids first
- No confusion about bidding order
- Clear visual indicator

---

## 🔄 Automatic Rotation

### How It Works:
1. Game starts → P1 is start bidder
2. Round 1 recorded → Rotate to P2
3. Round 2 recorded → Rotate to P3
4. Continue rotating...
5. After last player → Back to P1

### Saved in Data:
- Start bidder index saved to localStorage
- Persists across page refreshes
- Resumes correctly after reload

### Example After Refresh:
```
Before refresh: Round 5, Start Bidder: P5 (Eve)
Close browser...
Open browser...
After refresh: Round 5, Start Bidder: P5 (Eve) ✅
```

---

## 🎨 Visual Design

### Yellow Box:
```
┌─────────────────────────────────────┐
│ 👉 Start Bidder: P3 (Carol)        │
└─────────────────────────────────────┘
```

### Colors:
- Background: Light yellow (#fff3cd)
- Text: Dark yellow/brown (#856404)
- Bold font weight
- Rounded corners
- Padding for visibility

---

## 📊 Complete Example

### 3-Player Game (13 Rounds):

| Round | Cards | Start Bidder |
|-------|-------|--------------|
| 1     | 1     | P1           |
| 2     | 2     | P2           |
| 3     | 3     | P3           |
| 4     | 4     | P1           |
| 5     | 5     | P2           |
| 6     | 6     | P3           |
| 7     | 7     | P1           |
| 8     | 8     | P2           |
| 9     | 9     | P3           |
| 10    | 10    | P1           |
| 11    | 11    | P2           |
| 12    | 12    | P3           |
| 13    | 13    | P1           |

Pattern: P1 → P2 → P3 → P1 → P2 → P3...

---

## 🎯 Quick Reference

| Feature | Details |
|---------|---------|
| **Location** | Play Tab, above bid inputs |
| **Format** | 👉 Start Bidder: [Position] ([Name]) |
| **Color** | Yellow background |
| **Updates** | After each round |
| **Rotation** | P1 → P2 → P3 → ... → P1 |
| **Saved** | Yes, in localStorage |
| **Restored** | Yes, after page refresh |

---

**Now you always know who starts bidding! 👉✨**

