import tkinter as tk
from tkinter import messagebox
import json
import os
import random
from datetime import datetime

try:
    import winsound
    def beep(kind='ok'):
        freq = 1000 if kind == 'ok' else 500
        dur = 120 if kind == 'ok' else 180
        winsound.Beep(freq, dur)
except Exception:
    def beep(kind='ok'):
        pass

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(APP_DIR, 'data')
os.makedirs(DATA_DIR, exist_ok=True)
LEADERBOARD_FILE = os.path.join(DATA_DIR, 'leaderboard.json')
SAVE_FILE = os.path.join(DATA_DIR, 'savegame.json')

WORDS = {
    'Technology': [
        {'word': 'python', 'hint1': 'Programming language', 'hint2': 'Popular for AI and web development'},
        {'word': 'database', 'hint1': 'Data storage system', 'hint2': 'Used to organize records'},
        {'word': 'algorithm', 'hint1': 'Step-by-step solution', 'hint2': 'Important in computer science'},
        {'word': 'network', 'hint1': 'Connected computers', 'hint2': 'Lets devices communicate'},
        {'word': 'compiler', 'hint1': 'Translates code', 'hint2': 'Turns source code into machine code'}
    ],
    'Animals': [
        {'word': 'elephant', 'hint1': 'Largest land animal', 'hint2': 'Has a trunk'},
        {'word': 'tiger', 'hint1': 'Striped big cat', 'hint2': 'Lives in forests'},
        {'word': 'penguin', 'hint1': 'Bird that cannot fly', 'hint2': 'Lives in cold places'},
        {'word': 'giraffe', 'hint1': 'Very tall animal', 'hint2': 'Has a long neck'},
        {'word': 'dolphin', 'hint1': 'Smart sea animal', 'hint2': 'Uses clicks to communicate'}
    ],
    'Sports': [
        {'word': 'cricket', 'hint1': 'Popular bat-and-ball game', 'hint2': 'Very popular in India'},
        {'word': 'football', 'hint1': 'Played with a round ball', 'hint2': 'Known as soccer in some countries'},
        {'word': 'tennis', 'hint1': 'Racket sport', 'hint2': 'Played on a court'},
        {'word': 'hockey', 'hint1': 'Played with a stick', 'hint2': 'Can be on ice or field'},
        {'word': 'basketball', 'hint1': 'Ball into a hoop', 'hint2': 'Usually 5 players per team'}
    ],
    'Countries': [
        {'word': 'india', 'hint1': 'South Asian country', 'hint2': 'Capital is New Delhi'},
        {'word': 'japan', 'hint1': 'Island nation', 'hint2': 'Capital is Tokyo'},
        {'word': 'brazil', 'hint1': 'Largest country in South America', 'hint2': 'Famous for Rio and the Amazon'},
        {'word': 'canada', 'hint1': 'North American country', 'hint2': 'Known for cold weather and maple leaf'},
        {'word': 'egypt', 'hint1': 'Home of ancient pyramids', 'hint2': 'Located in North Africa'}
    ]
}

DEFAULT_SETTINGS = {'theme': 'dark', 'sound': True, 'timer_enabled': True, 'timer_seconds': 60}
DEFAULT_ACH = {'first_win': False, 'streak_3': False, 'perfect_game': False, 'no_hint_win': False, 'fast_30': False}

HANGMAN = [
"""
 -----
 |   |
 |
 |
 |
======
""",
"""
 -----
 |   |
 |   O
 |
 |
======
""",
"""
 -----
 |   |
 |   O
 |   |
 |
======
""",
"""
 -----
 |   |
 |   O
 |  /|
 |
======
""",
"""
 -----
 |   |
 |   O
 |  /|\\
 |
======
""",
"""
 -----
 |   |
 |   O
 |  /|\\
 |  /
======
""",
"""
 -----
 |   |
 |   O
 |  /|\\
 |  / \\
======
"""
]

class DataStore:
    def __init__(self):
        self.leaderboard = self.load_json(LEADERBOARD_FILE, [])
        self.settings = self.load_json(os.path.join(DATA_DIR, 'settings.json'), DEFAULT_SETTINGS.copy())
        self.achievements = self.load_json(os.path.join(DATA_DIR, 'achievements.json'), DEFAULT_ACH.copy())
        self.stats = self.load_json(
            os.path.join(DATA_DIR, 'stats.json'),
            {'games_played': 0, 'wins': 0, 'losses': 0, 'current_streak': 0, 'best_score': 0, 'total_score': 0}
        )

    def load_json(self, path, default):
        try:
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        return default

    def save_json(self, path, data):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    def save_all(self):
        self.save_json(os.path.join(DATA_DIR, 'settings.json'), self.settings)
        self.save_json(os.path.join(DATA_DIR, 'achievements.json'), self.achievements)
        self.save_json(os.path.join(DATA_DIR, 'stats.json'), self.stats)
        self.save_json(LEADERBOARD_FILE, self.leaderboard)

class HangmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Hangman Deluxe')
        self.root.geometry('900x700')
        self.root.minsize(850, 650)
        self.data = DataStore()
        self.apply_theme()

        self.player_name = ''
        self.selected_category = tk.StringVar(value='Technology')
        self.selected_difficulty = tk.StringVar(value='Medium')
        self.timer_value = self.data.settings.get('timer_seconds', 60)
        self.time_left = self.timer_value
        self.timer_job = None

        self.word_info = None
        self.word = ''
        self.guessed = []
        self.wrong = 0
        self.score = 0
        self.hints_used = 0
        self.round_start = None

        self.build_start_screen()
        self.check_autoload_save()

    def apply_theme(self):
        s = self.data.settings
        dark = s.get('theme', 'dark') == 'dark'
        self.colors = {
            'bg': '#111827' if dark else '#f3f4f6',
            'panel': '#1f2937' if dark else '#ffffff',
            'text': '#f9fafb' if dark else '#111827',
            'muted': '#9ca3af' if dark else '#6b7280',
            'accent': '#8b5cf6',
            'good': '#22c55e',
            'bad': '#ef4444',
            'warn': '#f59e0b',
            'info': '#3b82f6'
        }
        self.root.configure(bg=self.colors['bg'])

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def card(self, parent):
        return tk.Frame(
            parent,
            bg=self.colors['panel'],
            bd=0,
            highlightthickness=1,
            highlightbackground='#374151'
        )

    def button(self, parent, text, cmd, danger=False):
        c = self.colors['bad'] if danger else self.colors['accent']
        return tk.Button(
            parent,
            text=text,
            command=cmd,
            bg=c,
            fg='white',
            activebackground=c,
            activeforeground='white',
            relief='flat',
            padx=16,
            pady=8,
            font=('Helvetica', 11, 'bold')
        )

    def build_start_screen(self):
        self.clear()
        self.apply_theme()

        outer = tk.Frame(self.root, bg=self.colors['bg'])
        outer.pack(fill='both', expand=True, padx=24, pady=24)

        title = tk.Label(
            outer,
            text='HANGMAN DELUXE',
            font=('Helvetica', 28, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['text']
        )
        title.pack(pady=(8, 6))

        subtitle = tk.Label(
            outer,
            text='Modern Hangman game with categories, hints, score, timer, save/resume, and leaderboard',
            font=('Helvetica', 11),
            bg=self.colors['bg'],
            fg=self.colors['muted']
        )
        subtitle.pack(pady=(0, 18))

        center = self.card(outer)
        center.pack(fill='both', expand=True, padx=60, pady=20)

        tk.Label(
            center,
            text='Start Game',
            font=('Helvetica', 18, 'bold'),
            bg=self.colors['panel'],
            fg=self.colors['text']
        ).pack(pady=(18, 10))

        form = tk.Frame(center, bg=self.colors['panel'])
        form.pack(pady=10)

        self.name_var = tk.StringVar(value='')
        self.timer_var = tk.IntVar(value=self.data.settings.get('timer_seconds', 60))
        self.sound_var = tk.BooleanVar(value=self.data.settings.get('sound', True))
        self.theme_var = tk.StringVar(value=self.data.settings.get('theme', 'dark'))

        tk.Label(form, text='Player Name', bg=self.colors['panel'], fg=self.colors['text']).grid(row=0, column=0, sticky='w', pady=6, padx=6)
        tk.Entry(form, textvariable=self.name_var, font=('Helvetica', 12), width=24).grid(row=0, column=1, pady=6, padx=8)

        tk.Label(form, text='Category', bg=self.colors['panel'], fg=self.colors['text']).grid(row=1, column=0, sticky='w', pady=6, padx=6)
        tk.OptionMenu(form, self.selected_category, *WORDS.keys()).grid(row=1, column=1, pady=6, sticky='ew')

        tk.Label(form, text='Difficulty', bg=self.colors['panel'], fg=self.colors['text']).grid(row=2, column=0, sticky='w', pady=6, padx=6)
        tk.OptionMenu(form, self.selected_difficulty, 'Easy', 'Medium', 'Hard').grid(row=2, column=1, pady=6, sticky='ew')

        tk.Label(form, text='Timer (sec)', bg=self.colors['panel'], fg=self.colors['text']).grid(row=3, column=0, sticky='w', pady=6, padx=6)
        tk.Scale(form, from_=30, to=120, orient='horizontal', variable=self.timer_var, bg=self.colors['panel'], fg=self.colors['text'], highlightthickness=0).grid(row=3, column=1, pady=6, sticky='ew')

        tk.Label(form, text='Theme', bg=self.colors['panel'], fg=self.colors['text']).grid(row=4, column=0, sticky='w', pady=6, padx=6)
        tk.OptionMenu(form, self.theme_var, 'dark', 'light').grid(row=4, column=1, pady=6, sticky='ew')

        tk.Checkbutton(
            form,
            text='Sound effects',
            variable=self.sound_var,
            bg=self.colors['panel'],
            fg=self.colors['text'],
            selectcolor=self.colors['panel'],
            activebackground=self.colors['panel']
        ).grid(row=5, column=1, sticky='w', pady=8)

        btns = tk.Frame(center, bg=self.colors['panel'])
        btns.pack(pady=18)

        self.button(btns, 'Play', self.start_game).grid(row=0, column=0, padx=6)
        self.button(btns, 'Leaderboard', self.show_leaderboard).grid(row=0, column=1, padx=6)
        self.button(btns, 'Resume', self.resume_game).grid(row=0, column=2, padx=6)
        self.button(btns, 'Exit', self.root.destroy, danger=True).grid(row=0, column=3, padx=6)

        self.status = tk.Label(
            outer,
            text='Tip: Save your game anytime and use Resume later.',
            bg=self.colors['bg'],
            fg=self.colors['muted']
        )
        self.status.pack(pady=14)

    def check_autoload_save(self):
        if os.path.exists(SAVE_FILE):
            self.status.config(text='Save file detected. You can resume your game from the start screen.')

    def load_selected_word(self):
        self.word_info = random.choice(WORDS[self.selected_category.get()])
        self.word = self.word_info['word']

    def start_game(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning('Name required', 'Please enter a player name.')
            return

        self.player_name = name
        self.data.settings['theme'] = self.theme_var.get()
        self.data.settings['sound'] = bool(self.sound_var.get())
        self.data.settings['timer_enabled'] = True
        self.data.settings['timer_seconds'] = int(self.timer_var.get())
        self.data.save_all()

        self.apply_theme()
        self.max_attempts = {'Easy': 8, 'Medium': 6, 'Hard': 4}[self.selected_difficulty.get()]
        self.timer_value = int(self.timer_var.get())
        self.new_round(from_resume=False)
        self.build_game_screen()

    def build_game_screen(self):
        self.clear()
        self.apply_theme()

        top = tk.Frame(self.root, bg=self.colors['bg'])
        top.pack(fill='x', padx=18, pady=12)

        tk.Label(
            top,
            text=f'Player: {self.player_name}',
            bg=self.colors['bg'],
            fg=self.colors['text'],
            font=('Helvetica', 12, 'bold')
        ).pack(side='left')

        self.timer_label = tk.Label(
            top,
            text=f'Time Left: {self.time_left}',
            bg=self.colors['bg'],
            fg=self.colors['warn'],
            font=('Helvetica', 12, 'bold')
        )
        self.timer_label.pack(side='right')

        main = tk.Frame(self.root, bg=self.colors['bg'])
        main.pack(fill='both', expand=True, padx=18, pady=(0, 18))

        panel = self.card(main)
        panel.pack(fill='both', expand=True)

        self.hangman_label = tk.Label(panel, text='', font=('Courier', 12), bg=self.colors['panel'], fg=self.colors['text'], justify='left')
        self.hangman_label.pack(pady=8)

        self.word_label = tk.Label(panel, text='', font=('Helvetica', 30, 'bold'), bg=self.colors['panel'], fg=self.colors['text'])
        self.word_label.pack(pady=12)

        self.category_label = tk.Label(panel, text='', bg=self.colors['panel'], fg=self.colors['muted'], font=('Helvetica', 11))
        self.category_label.pack(pady=2)

        self.guessed_label = tk.Label(panel, text='Guessed: ', bg=self.colors['panel'], fg=self.colors['muted'], font=('Helvetica', 11))
        self.guessed_label.pack(pady=2)

        self.hint_label = tk.Label(panel, text='Hint: ', bg=self.colors['panel'], fg=self.colors['info'], font=('Helvetica', 11, 'italic'), wraplength=750, justify='left')
        self.hint_label.pack(pady=6)

        self.progress = tk.Canvas(panel, width=650, height=18, bg='#374151', highlightthickness=0)
        self.progress.pack(pady=10)

        self.entry = tk.Entry(panel, font=('Helvetica', 16), justify='center')
        self.entry.pack(pady=8)
        self.entry.bind('<Return>', lambda e: self.guess())

        btns = tk.Frame(panel, bg=self.colors['panel'])
        btns.pack(pady=10)

        self.button(btns, 'Guess', self.guess).grid(row=0, column=0, padx=6)
        self.button(btns, 'Hint', self.hint).grid(row=0, column=1, padx=6)
        self.button(btns, 'Save', self.save_game).grid(row=0, column=2, padx=6)
        self.button(btns, 'Restart', self.restart_game).grid(row=0, column=3, padx=6)
        self.button(btns, 'Home', self.go_home).grid(row=0, column=4, padx=6)

        self.score_label = tk.Label(panel, text='', bg=self.colors['panel'], fg=self.colors['text'], font=('Helvetica', 14, 'bold'))
        self.score_label.pack(pady=(14, 8))

        self.stats_label = tk.Label(panel, text='', bg=self.colors['panel'], fg=self.colors['text'], font=('Helvetica', 11), justify='left')
        self.stats_label.pack(pady=8)

        self.ach_text = tk.Label(panel, text='', bg=self.colors['panel'], fg=self.colors['muted'], font=('Helvetica', 10), justify='left', wraplength=750)
        self.ach_text.pack(padx=14, pady=8)

        self.update_screen()
        self.round_start = datetime.now()
        self.start_timer()

    def new_round(self, from_resume=False):
        if not from_resume:
            self.load_selected_word()
            self.guessed = []
            self.wrong = 0
            self.score = 0
            self.hints_used = 0
            self.time_left = self.timer_value if self.data.settings.get('timer_enabled', True) else 0
        self.round_start = datetime.now()

    def update_screen(self):
        hidden = ' '.join([c.upper() if c in self.guessed else '_' for c in self.word])
        self.word_label.config(text=hidden)
        self.category_label.config(text=f'Category: {self.selected_category.get()} | Difficulty: {self.selected_difficulty.get()} | Word Length: {len(self.word)} letters')
        self.guessed_label.config(text='Guessed: ' + (', '.join([x.upper() for x in self.guessed]) if self.guessed else 'None'))
        self.hint_label.config(text='Hint: ' + (self.word_info['hint1'] if self.hints_used == 0 else self.word_info['hint2'] if self.hints_used == 1 else 'No more hints'))
        self.hangman_label.config(text=HANGMAN[min(self.wrong, len(HANGMAN)-1)])
        self.score_label.config(text=f'Score: {self.score}')
        self.stats_label.config(
            text=f"Games Played: {self.data.stats['games_played']}\n"
                 f"Wins: {self.data.stats['wins']}\n"
                 f"Losses: {self.data.stats['losses']}\n"
                 f"Win Rate: {self.win_rate():.1f}%\n"
                 f"Best Score: {self.data.stats.get('best_score', 0)}\n"
                 f"Current Streak: {self.data.stats.get('current_streak', 0)}"
        )
        ach = []
        for k, v in self.data.achievements.items():
            if v:
                ach.append(k.replace('_', ' ').title())
        self.ach_text.config(text='\n'.join(ach) if ach else 'No achievements yet')
        if self.time_left is not None:
            self.timer_label.config(text=f'Time Left: {self.time_left}')
        self.draw_progress()

    def draw_progress(self):
        self.progress.delete('all')
        total = self.max_attempts
        used = min(self.wrong, total)
        w = 650 * (used / total if total else 0)
        self.progress.create_rectangle(0, 0, 650, 18, fill='#374151', outline='')
        color = self.colors['good'] if used < total * 0.5 else self.colors['warn'] if used < total - 1 else self.colors['bad']
        self.progress.create_rectangle(0, 0, w, 18, fill=color, outline='')

    def win_rate(self):
        gp = self.data.stats['games_played']
        return (self.data.stats['wins'] / gp * 100) if gp else 0.0

    def guess(self):
        letter = self.entry.get().strip().lower()
        self.entry.delete(0, 'end')
        if len(letter) != 1 or not letter.isalpha():
            messagebox.showwarning('Invalid input', 'Enter exactly one letter.')
            return
        if letter in self.guessed:
            messagebox.showwarning('Already guessed', 'You already tried this letter.')
            return

        self.guessed.append(letter)

        if letter in self.word:
            self.score += 10
            if self.data.settings.get('sound', True):
                beep('ok')
        else:
            self.wrong += 1
            self.score -= 5
            if self.data.settings.get('sound', True):
                beep('bad')

        self.evaluate()
        self.update_screen()

    def hint(self):
        if self.hints_used >= 2:
            messagebox.showinfo('Hint', 'No more hints available.')
            return
        self.hints_used += 1
        self.score = max(0, self.score - 2)
        self.update_screen()

    def evaluate(self):
        if all(c in self.guessed for c in self.word):
            self.end_game(True)
        elif self.wrong >= self.max_attempts:
            self.end_game(False)
        elif self.time_left == 0:
            self.end_game(False, timeout=True)

    def start_timer(self):
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        if not self.data.settings.get('timer_enabled', True):
            return

        def tick():
            if self.time_left <= 0:
                self.time_left = 0
                self.update_screen()
                self.end_game(False, timeout=True)
                return
            self.time_left -= 1
            self.update_screen()
            self.timer_job = self.root.after(1000, tick)

        self.timer_job = self.root.after(1000, tick)

    def end_game(self, won, timeout=False):
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.data.stats['games_played'] += 1

        if won:
            self.data.stats['wins'] += 1
            self.data.stats['current_streak'] = self.data.stats.get('current_streak', 0) + 1
            self.score += 50
            self.data.stats['best_score'] = max(self.data.stats.get('best_score', 0), self.score)
            self.data.stats['total_score'] = self.data.stats.get('total_score', 0) + self.score

            if self.data.settings.get('sound', True):
                beep('ok')

            if not self.data.achievements.get('first_win'):
                self.data.achievements['first_win'] = True
            if self.data.stats['current_streak'] >= 3:
                self.data.achievements['streak_3'] = True
            if self.wrong == 0:
                self.data.achievements['perfect_game'] = True
            if self.hints_used == 0:
                self.data.achievements['no_hint_win'] = True
            if self.time_left >= 30:
                self.data.achievements['fast_30'] = True

            self.save_leaderboard(True)
            self.data.save_all()
            self.update_screen()
            messagebox.showinfo('Congratulations!', f'You won!\nWord: {self.word.upper()}\nFinal Score: {self.score}')
        else:
            self.data.stats['losses'] += 1
            self.data.stats['current_streak'] = 0
            self.data.stats['total_score'] = self.data.stats.get('total_score', 0) + self.score

            if self.data.settings.get('sound', True):
                beep('bad')

            self.save_leaderboard(False)
            self.data.save_all()
            self.update_screen()
            msg = 'Time is up!' if timeout else 'Game Over!'
            messagebox.showerror('Game Over', f'{msg}\nWord: {self.word.upper()}\nFinal Score: {self.score}')

        self.update_screen()
        self.ask_restart()

    def save_leaderboard(self, won):
        entry = {
            'name': self.player_name,
            'score': self.score,
            'won': won,
            'category': self.selected_category.get(),
            'difficulty': self.selected_difficulty.get(),
            'attempts_used': self.wrong,
            'time_left': self.time_left,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M')
        }
        lb = self.data.leaderboard
        lb.append(entry)
        lb[:] = sorted(lb, key=lambda x: (x['score'], x['won']), reverse=True)[:20]
        self.data.save_json(LEADERBOARD_FILE, lb)

    def ask_restart(self):
        if messagebox.askyesno('Play Again', 'Do you want to play again?'):
            self.restart_game()
        else:
            self.go_home()

    def restart_game(self):
        self.new_round(from_resume=False)
        self.build_game_screen()

    def go_home(self):
        self.build_start_screen()

    def save_game(self):
        state = {
            'player_name': self.player_name,
            'category': self.selected_category.get(),
            'difficulty': self.selected_difficulty.get(),
            'word': self.word,
            'word_info': self.word_info,
            'guessed': self.guessed,
            'wrong': self.wrong,
            'score': self.score,
            'hints_used': self.hints_used,
            'time_left': self.time_left,
            'timer_value': self.timer_value,
            'max_attempts': self.max_attempts,
            'settings': self.data.settings,
            'stats': self.data.stats,
            'achievements': self.data.achievements
        }
        self.data.save_json(SAVE_FILE, state)
        messagebox.showinfo('Saved', 'Game saved successfully.')

    def resume_game(self):
        if not os.path.exists(SAVE_FILE):
            messagebox.showwarning('No save file', 'No saved game found.')
            return

        with open(SAVE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)

        self.player_name = state['player_name']
        self.selected_category.set(state['category'])
        self.selected_difficulty.set(state['difficulty'])
        self.word = state['word']
        self.word_info = state['word_info']
        self.guessed = state['guessed']
        self.wrong = state['wrong']
        self.score = state['score']
        self.hints_used = state['hints_used']
        self.time_left = state['time_left']
        self.timer_value = state.get('timer_value', 60)
        self.max_attempts = state.get('max_attempts', 6)
        self.data.settings = state.get('settings', self.data.settings)
        self.data.stats = state.get('stats', self.data.stats)
        self.data.achievements = state.get('achievements', self.data.achievements)

        self.apply_theme()
        self.build_game_screen()
        self.update_screen()
        self.start_timer()

    def show_leaderboard(self):
        lb = self.data.leaderboard[:10]
        win = tk.Toplevel(self.root)
        win.title('Leaderboard')
        win.geometry('720x420')
        win.configure(bg=self.colors['bg'])

        tk.Label(win, text='Top Scores', font=('Helvetica', 18, 'bold'), bg=self.colors['bg'], fg=self.colors['text']).pack(pady=14)

        cols = ('Name', 'Score', 'Won', 'Category', 'Difficulty', 'Attempts', 'Time Left', 'Date')
        frame = tk.Frame(win, bg=self.colors['bg'])
        frame.pack(fill='both', expand=True, padx=14, pady=10)

        for i, c in enumerate(cols):
            tk.Label(frame, text=c, bg=self.colors['panel'], fg=self.colors['text'], width=10, font=('Helvetica', 10, 'bold'), bd=1, relief='solid').grid(row=0, column=i, sticky='nsew')

        for r, e in enumerate(lb, start=1):
            vals = [e['name'], e['score'], 'Yes' if e['won'] else 'No', e['category'], e['difficulty'], e['attempts_used'], e['time_left'], e['date']]
            for c, v in enumerate(vals):
                tk.Label(frame, text=str(v), bg=self.colors['bg'], fg=self.colors['text'], width=10, bd=1, relief='solid').grid(row=r, column=c, sticky='nsew')

        if not lb:
            tk.Label(win, text='No leaderboard data yet.', bg=self.colors['bg'], fg=self.colors['muted']).pack(pady=20)

    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    root = tk.Tk()
    app = HangmanApp(root)
    app.run()
