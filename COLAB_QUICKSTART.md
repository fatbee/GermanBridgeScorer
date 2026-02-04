# 🚀 Google Colab Quick Start Guide

## Fastest Way to Run (3 Steps!)

### Step 1: Open Google Colab
Go to: **https://colab.research.google.com/**

### Step 2: Upload the Notebook
1. Click **File** → **Upload notebook**
2. Click **Choose File**
3. Select `german_bridge_scorer.ipynb` from your computer
4. Wait for upload to complete

### Step 3: Run It!
1. Click **Runtime** → **Run all** (or press `Ctrl+F9`)
2. Wait a few seconds for cells to execute
3. Scroll down to see the interactive interface
4. Start scoring! 🎉

---

## 📱 Using the Interface

### First Time Setup (Do Once)
1. **Add Players**: 
   - Type a player name (e.g., "Alice")
   - Click "Add Player"
   - Repeat for all players (you need at least 2)

### Recording Each Game
1. Select **Declarer** from dropdown
2. Select **Partner** from dropdown
3. Choose **Contract** (Clubs/Diamonds/Hearts/Spades/No Trump)
4. Enter **Tricks Needed** (usually 7)
5. Enter **Tricks Won** (0-13)
6. Check **Doubled** if applicable
7. Click **Record Game**
8. See the result instantly!

### Viewing Results
- Click **Show Leaderboard** → See rankings and stats
- Click **Show History** → See all games played

---

## 💡 Example Session

```
1. Add players: "Alice", "Bob", "Carol", "Dave"

2. Record game:
   - Declarer: Alice
   - Partner: Bob
   - Contract: Hearts
   - Tricks Needed: 7
   - Tricks Won: 9
   - Doubled: No
   → Result: ✓ Made - Score: +350 points

3. Show Leaderboard:
   Player  Total Score  Games Played  Games Won  Win Rate %
   Alice   350          1             1          100.0
   Bob     350          1             1          100.0
   Carol   0            0             0          0.0
   Dave    0            0             0          0.0
```

---

## 🔧 Troubleshooting

### "No module named 'ipywidgets'"
- This shouldn't happen in Colab (it's pre-installed)
- If it does, add a cell at the top with: `!pip install ipywidgets`

### Widgets not showing
- Make sure you ran ALL cells (Runtime → Run all)
- Try refreshing the page and running again

### Dropdowns are empty
- You need to add players first!
- Use the "Player Management" section at the top

### Want to start over?
- Click **Runtime** → **Restart runtime**
- Then **Runtime** → **Run all**

---

## 💾 Saving Your Data

### Option 1: Download the Notebook
- **File** → **Download** → **Download .ipynb**
- Your data is saved in the notebook's memory
- Upload it again later to continue

### Option 2: Save to Google Drive
- **File** → **Save a copy in Drive**
- Your data persists in your Google Drive
- Open from Drive anytime

### Option 3: Export Results
- Click "Show Leaderboard" or "Show History"
- Select the table and copy (Ctrl+C)
- Paste into Excel/Google Sheets

---

## 🎯 Pro Tips

1. **Keep the tab open** - Closing the tab loses unsaved data
2. **Save frequently** - Use "Save a copy in Drive" option
3. **Add all players first** - Makes recording games faster
4. **Check your inputs** - Can't undo recorded games easily
5. **Use history** - Review past games to verify scores

---

## 📊 Understanding the Scores

### High-Value Contracts
- **No Trump**: 40 points/trick (highest)
- **Hearts/Spades**: 30 points/trick (major suits)
- **Clubs/Diamonds**: 20 points/trick (minor suits)

### Bonuses
- Making contract: +50 bonus
- Overtricks: Extra points per trick
- Doubled: Everything ×2

### Penalties
- Each undertrick: -50 points
- Doubled undertricks: -100 points each

---

## 🌐 Sharing with Friends

### Method 1: Share the Notebook
1. Save to Google Drive
2. Right-click → Share
3. Give "Viewer" or "Editor" access
4. They can make their own copy

### Method 2: Share the File
- Send them `german_bridge_scorer.ipynb`
- They upload to their own Colab
- Everyone has their own scorer

---

**Ready to play? Open Colab and have fun! 🎴**

