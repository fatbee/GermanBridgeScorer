# 🎴 German Bridge Scorer (德國橋牌計分器)

A Progressive Web App (PWA) for scoring German Bridge games with 2-8 players.

[![Live Demo](https://img.shields.io/badge/Live-Demo-success)](https://fatbee.github.io/GermanBridgeScorer/GermanBridge.html)
[![PWA](https://img.shields.io/badge/PWA-Ready-blue)](https://fatbee.github.io/GermanBridgeScorer/GermanBridge.html)

## ✨ Features

- 📱 **Progressive Web App** - Install like a native app on any device
- 🎮 **2-8 Players** - Flexible player count with dynamic positions
- 💾 **Auto-Save** - All data automatically saved to browser storage
- 📡 **Offline Support** - Works without internet connection
- 🎴 **Random Trump** - Automatic trump card generation (♠ ♥ ♦ ♣)
- ✅ **Smart Validation** - Real-time bid and trick validation
- 👉 **Start Bidder Rotation** - Automatic rotation each round
- 📊 **Live Standings** - Current scores by position
- 🏆 **Final Rankings** - End-game scores sorted by points
- 🗑️ **Clear Data** - Easy reset for new games

## 🚀 Quick Start

### Use Online (Easiest)

**Just visit:** https://fatbee.github.io/GermanBridgeScorer/GermanBridge.html

**Install as App:**
- **Android**: Tap "Add to Home screen" in Chrome
- **iOS**: Tap Share → "Add to Home Screen" in Safari
- **Desktop**: Click install icon in address bar

### Run Locally

```bash
# Clone the repository
git clone https://github.com/fatbee/GermanBridgeScorer.git
cd GermanBridgeScorer

# Start local server
python start_server.py

# Open in browser
# http://localhost:8000/GermanBridge.html
```

## 🎮 How to Play

### 1. Setup
1. Add players (2-8 players)
2. Click "Start Game"

### 2. Play Rounds
1. **Set cards** - Number of cards for this round
2. **Choose trump** - Select suit or use Random
3. **Enter bids** - Each player's bid (total must NOT equal cards)
4. **Submit bids** - Validates and shows trump
5. **Enter tricks** - Tricks won by each player (total must equal cards)
6. **Submit tricks** - Records round and shows scores

### 3. View Results
- **Standings** - Current scores by position
- **History** - Detailed round-by-round results
- **Finish Game** - Final scores and winner

## 📖 Game Rules

### German Bridge Basics
- **Players**: 2-8 (traditionally 4)
- **Rounds**: Typically 13 rounds with increasing cards
- **Bidding**: Total bids must NOT equal number of cards
- **Scoring**:
  - Made contract: (tricks won)² + 10
  - Failed contract: -(difference)²

### Example Scoring
- Bid 3, Won 3: 3² + 10 = **19 points** ✅
- Bid 3, Won 2: -(3-2)² = **-1 point** ❌
- Bid 3, Won 5: -(5-3)² = **-4 points** ❌

## 📱 PWA Installation

### Android (Chrome)
1. Open the app URL
2. Tap ⋮ menu → "Install app"
3. Tap "Install"
4. Icon appears on home screen

### iPhone/iPad (Safari)
1. Open the app URL
2. Tap Share button (□↑)
3. Tap "Add to Home Screen"
4. Tap "Add"

### Desktop (Chrome/Edge)
1. Open the app URL
2. Click install icon (⊕) in address bar
3. Click "Install"

## 📂 Project Structure

```
GermanBridgeScorer/
├── GermanBridge.html          # Main PWA app
├── manifest.json              # PWA configuration
├── service-worker.js          # Offline support
├── icon-192.png              # App icon (small)
├── icon-512.png              # App icon (large)
├── german_bridge_scorer.py   # Python CLI version
├── generate_icons.py         # Icon generator
├── start_server.py           # Local test server
├── demo.py                   # 4-player demo
└── demo_5players.py          # 5-player demo
```

## 🛠️ Development

### Requirements
- Python 3.6+ (for CLI version and tools)
- Modern web browser (for PWA)
- Pillow (for icon generation): `pip install pillow`

### Generate Icons
```bash
python generate_icons.py
```

### Run Local Server
```bash
python start_server.py
```

### Run Tests
```bash
python demo.py          # 4-player demo
python demo_5players.py # 5-player demo
```

## 💾 Data Storage

- **Local Storage**: All data saved in browser localStorage
- **Privacy**: 100% local, never sent anywhere
- **Persistence**: Data survives page refresh and browser restart
- **Clear Data**: Button available in Setup tab

## 🎯 Browser Support

| Browser | PWA Install | Offline | Full Screen |
|---------|-------------|---------|-------------|
| Chrome (Android) | ✅ | ✅ | ✅ |
| Safari (iOS) | ✅ | ✅ | ✅ |
| Chrome (Desktop) | ✅ | ✅ | ✅ |
| Edge (Desktop) | ✅ | ✅ | ✅ |
| Samsung Internet | ✅ | ✅ | ✅ |

## 📧 Contact

- GitHub: [@fatbee](https://github.com/fatbee)
- Repository: [GermanBridgeScorer](https://github.com/fatbee/GermanBridgeScorer)

---

**Start playing now:** https://fatbee.github.io/GermanBridgeScorer/GermanBridge.html 🎴
