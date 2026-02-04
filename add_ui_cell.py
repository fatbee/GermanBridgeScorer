#!/usr/bin/env python3
"""Add interactive UI cell to the notebook"""
import json

# Read existing notebook
with open('GermanBridge_Colab.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Interactive UI code
ui_code = '''# Interactive UI
class GermanBridgeUI:
    def __init__(self):
        self.scorer = GermanBridgeScorer()
        self.output = widgets.Output()
        self.setup_ui()
    
    def setup_ui(self):
        title = widgets.HTML("<h2>🎴 German Bridge Scorer</h2>")
        self.tab = widgets.Tab()
        self.tab.children = [self.create_setup_tab(), self.create_game_tab(), self.create_results_tab()]
        self.tab.set_title(0, '👥 Setup')
        self.tab.set_title(1, '🎮 Play')
        self.tab.set_title(2, '📊 Results')
        display(title, self.tab, self.output)
    
    def create_setup_tab(self):
        self.player_name_input = widgets.Text(description='Name:', placeholder='Enter player name')
        add_btn = widgets.Button(description='➕ Add Player', button_style='success')
        add_btn.on_click(self.add_player)
        self.player_list = widgets.Textarea(description='Players:', disabled=True, rows=5)
        self.num_players_select = widgets.IntSlider(min=2, max=8, value=4, description='Count:')
        start_btn = widgets.Button(description='🚀 Start Game', button_style='primary')
        start_btn.on_click(self.start_game)
        return widgets.VBox([
            widgets.HTML("<h3>Add Players</h3>"),
            self.player_name_input, add_btn, self.player_list,
            widgets.HTML("<h3>Start Game</h3>"),
            self.num_players_select, start_btn
        ])
    
    def create_game_tab(self):
        self.num_cards_input = widgets.IntText(value=3, description='Cards:', min=1, max=13)
        self.trump_select = widgets.Dropdown(
            options=[('Random', ''), ('♠ Spades', '♠'), ('♥ Hearts', '♥'), ('♦ Diamonds', '♦'), ('♣ Clubs', '♣')],
            description='Trump:'
        )
        self.bid_box = widgets.VBox([])
        self.tricks_box = widgets.VBox([])
        record_btn = widgets.Button(description='✅ Record Round', button_style='success')
        record_btn.on_click(self.record_round)
        return widgets.VBox([
            widgets.HTML("<h3>Round Settings</h3>"),
            self.num_cards_input, self.trump_select,
            widgets.HTML("<h3>Bids (Total ≠ cards!)</h3>"),
            self.bid_box,
            widgets.HTML("<h3>Tricks Won (Total = cards)</h3>"),
            self.tricks_box,
            record_btn
        ])
    
    def create_results_tab(self):
        standings_btn = widgets.Button(description='🏆 Standings', button_style='info')
        standings_btn.on_click(self.show_standings)
        history_btn = widgets.Button(description='📜 History', button_style='info')
        history_btn.on_click(self.show_history)
        finish_btn = widgets.Button(description='🎉 Finish', button_style='warning')
        finish_btn.on_click(self.finish_game)
        return widgets.VBox([widgets.HTML("<h3>View Results</h3>"), standings_btn, history_btn, finish_btn])
    
    def add_player(self, btn):
        name = self.player_name_input.value.strip()
        if name:
            if self.scorer.add_player(name):
                self.player_name_input.value = ''
                self.update_player_list()
                with self.output:
                    clear_output()
                    print(f'✅ Added {name}')
            else:
                with self.output:
                    clear_output()
                    print(f'⚠️ {name} already exists')
    
    def update_player_list(self):
        players = self.scorer.get_players()
        self.player_list.value = '\\n'.join([f"{i+1}. {p}" for i, p in enumerate(players)])
    
    def start_game(self, btn):
        players = self.scorer.get_players()
        num_players = self.num_players_select.value
        if len(players) < num_players:
            with self.output:
                clear_output()
                print(f'❌ Need {num_players} players. You have {len(players)}.')
            return
        selected_players = players[:num_players]
        self.scorer.start_new_game(selected_players)
        positions = self.scorer.current_game['positions']
        self.bid_inputs = {}
        self.trick_inputs = {}
        bid_widgets = []
        trick_widgets = []
        for pos, name in zip(positions, selected_players):
            self.bid_inputs[pos] = widgets.IntText(value=0, description=f'{pos} ({name}):', min=0)
            self.trick_inputs[pos] = widgets.IntText(value=0, description=f'{pos} ({name}):', min=0)
            bid_widgets.append(self.bid_inputs[pos])
            trick_widgets.append(self.trick_inputs[pos])
        self.bid_box.children = bid_widgets
        self.tricks_box.children = trick_widgets
        with self.output:
            clear_output()
            print(f'✅ Game started with {num_players} players!')
            print(f'Positions: {", ".join(positions)}')
            print('\\n👉 Go to Play tab!')
        self.tab.selected_index = 1
    
    def record_round(self, btn):
        if not self.scorer.current_game:
            with self.output:
                clear_output()
                print('❌ No game in progress!')
            return
        num_cards = self.num_cards_input.value
        trump = self.trump_select.value if self.trump_select.value else None
        positions = self.scorer.current_game['positions']
        bids = {pos: self.bid_inputs[pos].value for pos in positions}
        tricks = {pos: self.trick_inputs[pos].value for pos in positions}
        try:
            scores, trump_used = self.scorer.record_round(bids, tricks, num_cards, trump)
            with self.output:
                clear_output()
                print(f'✅ Round {self.scorer.current_game["current_round"]-1} recorded!')
                print(f'🎴 Trump: {trump_used} {self.scorer.get_trump_name(trump_used)}')
                print(f'\\n📊 Scores:')
                for pos in positions:
                    status = '✓' if bids[pos] == tricks[pos] else '✗'
                    print(f'  {status} {pos}: Bid {bids[pos]}, Won {tricks[pos]} → {scores[pos]:+d}')
                print(f'\\n🏆 Current Standings:')
                standings = self.scorer.get_current_scores()
                for _, row in standings.iterrows():
                    print(f'  {row["Position"]} {row["Name"]:15s} {row["Total Score"]:+5d}')
            for pos in positions:
                self.bid_inputs[pos].value = 0
                self.trick_inputs[pos].value = 0
        except Exception as e:
            with self.output:
                clear_output()
                print(f'❌ Error: {e}')
    
    def show_standings(self, btn):
        standings = self.scorer.get_current_scores()
        with self.output:
            clear_output()
            if standings is not None:
                print('🏆 CURRENT STANDINGS (by position)')
                print('='*50)
                print(standings.to_string(index=False))
            else:
                print('❌ No game in progress')
    
    def show_history(self, btn):
        history = self.scorer.get_round_history()
        with self.output:
            clear_output()
            if history is not None and not history.empty:
                print('📜 ROUND HISTORY')
                print('='*70)
                print(history.to_string(index=False))
            else:
                print('❌ No rounds played yet')
    
    def finish_game(self, btn):
        final = self.scorer.finish_game()
        with self.output:
            clear_output()
            if final is not None:
                print('🎉 GAME FINISHED!')
                print('='*50)
                print('🏆 FINAL SCORES (by points):')
                print(final.to_string(index=False))
                winner = final.iloc[0]
                print(f'\\n👑 WINNER: {winner["Name"]} ({winner["Position"]}) with {winner["Total Score"]} points!')
            else:
                print('❌ No game to finish')

# Create and display UI
ui = GermanBridgeUI()
print('\\n✨ Interactive UI loaded! Use the tabs above.')'''

# Add UI cell
nb["cells"].append({
    "cell_type": "code",
    "metadata": {},
    "source": ui_code,
    "execution_count": None,
    "outputs": []
})

# Save
with open('GermanBridge_Colab.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=2, ensure_ascii=False)

print("UI cell added successfully!")

