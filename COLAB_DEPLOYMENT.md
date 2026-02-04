# 🚀 How to Deploy to Google Colab

## Method 1: Upload File (Easiest)

### Step 1: Download the Notebook
- Download `GermanBridge_Colab.ipynb` from your local folder

### Step 2: Upload to Colab
1. Go to https://colab.research.google.com/
2. Click **File** → **Upload notebook**
3. Select `GermanBridge_Colab.ipynb`
4. The notebook will open in Colab

### Step 3: Run the Notebook
1. Click **Runtime** → **Run all** (or press Ctrl+F9)
2. Wait for all cells to execute
3. See the demo output!

---

## Method 2: Upload to Your Existing Colab

If you already have a Colab notebook at:
https://colab.research.google.com/drive/1blal8dxOrysHAEfUIoFFgB4bT6kJ-UQh

### Option A: Replace Content
1. Open your existing notebook
2. Delete all existing cells
3. Copy all cells from `GermanBridge_Colab.ipynb`
4. Paste into your notebook
5. Save (Ctrl+S)

### Option B: Copy-Paste Code
1. Open your existing notebook
2. Create new cells and copy the code from each cell in `GermanBridge_Colab.ipynb`:
   - Cell 1: Install & Import
   - Cell 2: Scorer Class
   - Cell 3: Demo
   - Cell 4: Custom Game

---

## Method 3: Upload to Google Drive

### Step 1: Upload to Drive
1. Go to https://drive.google.com/
2. Upload `GermanBridge_Colab.ipynb` to any folder
3. Right-click the file → **Open with** → **Google Colaboratory**

### Step 2: Share (Optional)
1. Click **Share** button in top-right
2. Set permissions (anyone with link, etc.)
3. Copy the link to share with others

---

## 📝 Quick Start After Deployment

Once the notebook is open in Colab:

1. **Run Cell 1**: Install dependencies
   ```
   ✅ Ready!
   ```

2. **Run Cell 2**: Load the scorer class
   ```
   ✅ GermanBridgeScorer class loaded!
   ```

3. **Run Cell 3**: See a quick demo
   - 3 players (Alice, Bob, Carol)
   - 2 rounds with random trump
   - Shows standings and winner

4. **Run Cell 4**: Create your own game
   - Edit player names
   - Edit bids and tricks
   - Play multiple rounds

---

## 🎮 Using the Notebook

### For a Quick Demo
Just run **Cell 3** to see how it works!

### For Your Own Game

Edit **Cell 4**:

```python
# Change player names
players = ["Your Name", "Friend 1", "Friend 2", "Friend 3", "Friend 4"]

# Change number of cards
num_cards = 10

# Change bids (total must NOT equal num_cards!)
bids = {positions[0]: 3, positions[1]: 2, ...}

# Change tricks won (total must equal num_cards)
tricks = {positions[0]: 3, positions[1]: 2, ...}
```

### To Play Multiple Rounds

Copy the round code in Cell 4 and paste it multiple times with different bids/tricks:

```python
# Round 1
bids = {...}
tricks = {...}
scores, trump = my_scorer.record_round(bids, tricks, num_cards=10)

# Round 2
bids = {...}
tricks = {...}
scores, trump = my_scorer.record_round(bids, tricks, num_cards=10)

# Round 3
bids = {...}
tricks = {...}
scores, trump = my_scorer.record_round(bids, tricks, num_cards=10)

# Finish and see final scores
final = my_scorer.finish_game()
print(final)
```

---

## ✨ Features in the Colab Notebook

- ✅ **2-8 Players**: Flexible player count
- ✅ **Random Trump**: Auto-generates ♠ ♥ ♦ ♣
- ✅ **Custom Cards**: Any number per round
- ✅ **Auto Validation**: Checks bid rules
- ✅ **Auto Scoring**: Calculates points automatically
- ✅ **Standings**: View by position during game
- ✅ **Final Scores**: Ranked by points at end

---

## 🆘 Troubleshooting

### "Module not found" error
- Make sure you ran **Cell 1** first (installs pandas)

### "No game in progress" error
- Make sure you ran `scorer.start_new_game([...])` first

### "Invalid bids" error
- Total bids must NOT equal the number of cards
- Example: For 10 cards, total bids can be 9, 11, 8, etc. but NOT 10

### "Total tricks must equal X" error
- The sum of all tricks won must equal the number of cards in the round

---

## 📱 Sharing Your Notebook

After uploading to Colab:

1. Click **Share** (top-right corner)
2. Change to "Anyone with the link"
3. Copy the link
4. Share with friends!

They can:
- View your notebook
- Run it themselves
- Make their own copy (File → Save a copy in Drive)

---

**Enjoy your German Bridge games on Google Colab! 🎉**

