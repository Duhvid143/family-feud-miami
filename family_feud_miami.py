import tkinter as tk
from tkinter import messagebox
import difflib
import random

# Game Data
# Format: {"question": "...", "answers": [("Answer", Points), ...]}
# Q1-Q3: Round 1 (1x)
# Q4-Q6: Round 2 (1x)
# Q7-Q9: Round 3 (2x)
# Q10-Q12: Round 4 (2x)
# Q13-Q15: Round 5 (3x)

questions_data = [
    # ROUND 1
    {"question": "Name a food people in Miami eat all the time", "answers": [("Cuban sandwich", 40), ("Ceviche", 20), ("Empanadas", 15), ("Croquettes", 10), ("Stone crabs", 8), ("Key lime pie", 7)]},
    {"question": "Name a drink adults order at a party", "answers": [("Mojito/rum drink", 29), ("Beer", 27), ("Wine", 19), ("Cocktail/mixed drink", 15), ("Soda", 10)]},
    {"question": "Name something people bring to a BBQ", "answers": [("Meat", 30), ("Sides/potato salad", 25), ("Drinks/beer", 20), ("Condiments", 15), ("Desserts/fruit", 10)]},
    
    # ROUND 2
    {"question": "Name something people always forget at home", "answers": [("Phone", 34), ("Wallet/keys", 27), ("Sunglasses", 18), ("Charger", 12), ("Sanitizer", 9)]},
    {"question": "Name something people do first in the morning", "answers": [("Check phone", 37), ("Drink coffee", 28), ("Shower", 16), ("Brush teeth", 11), ("Stretch/exercise", 8)]},
    {"question": "Name a reason someone might be late", "answers": [("Traffic", 35), ("Alarm didn't go off", 24), ("Forgot something", 18), ("Needed coffee", 11), ("Parking", 8)]},

    # ROUND 3 (Double)
    {"question": "Name something adults pretend to like", "answers": [("Kale/health food", 23), ("Reality TV", 20), ("Yoga/exercise", 14), ("Running/jogging", 10), ("Work/socializing", 8)]},
    {"question": "Name something people do at a party", "answers": [("Dance", 33), ("Talk/chat", 26), ("Eat", 19), ("Take photos", 12), ("Play games", 10)]},
    {"question": "Name a reason people go to South Beach", "answers": [("Beach/swimming", 40), ("Nightlife/clubs", 26), ("Hang out/relax", 15), ("Brunch/eat", 12), ("People watching", 7)]},
    
    # ROUND 4 (Double)
    {"question": "Name something you always see in Miami", "answers": [("Palm trees/beaches", 30), ("Art Deco buildings", 25), ("Luxury cars", 20), ("People in shorts", 15), ("Scooters", 10)]},
    {"question": "Name something Miami people put lime on", "answers": [("Tacos", 37), ("Drinks/mojitos", 26), ("Seafood/ceviche", 18), ("Salad", 11), ("Fruit", 8)]},
    {"question": "Name something heard late at night", "answers": [("Cars/traffic", 35), ("Neighbors talking", 23), ("Music/partying", 19), ("Fireworks", 12), ("Sirens", 11)]},

    # ROUND 5 (Triple)
    {"question": "Name a popular Miami weekend activity", "answers": [("Beach", 34), ("Going out to eat/brunch", 25), ("Bar/club", 18), ("Shopping", 13), ("Family BBQ", 10)]},
    {"question": "Name something in every Miami car", "answers": [("Sunglasses", 32), ("Air freshener", 24), ("Phone charger", 20), ("Water bottle", 14), ("Umbrella", 8)]},
    {"question": "Name a popular Miami snack", "answers": [("Croquettes", 23), ("Plantain chips", 20), ("Empanadas", 19), ("Fruit cup", 15), ("Pastelitos", 13)]},

    # EXTENDED MIAMI QUESTIONS
    {"question": "Name a famous Miami celebrity", "answers": [("Pitbull / Miami-born rapper", 30), ("Gloria Estefan / Cuban-American singer", 25), ("Jennifer Lopez", 20), ("Shakira", 15), ("Dwayne 'The Rock' Johnson", 10)]},
    {"question": "Name a popular sport in Miami", "answers": [("Basketball / Miami Heat", 35), ("Football / Miami Dolphins", 25), ("Baseball / Miami Marlins", 20), ("Soccer / Inter Miami CF", 10), ("Hockey / Florida Panthers", 10)]},
    {"question": "Name a Miami stereotype", "answers": [("Bad drivers/traffic chaos", 35), ("Superficial/fake people", 25), ("Party city/non-stop nightlife", 20), ("Everyone speaks Spanish", 10), ("Plastic surgery obsession", 10)]},
    {"question": "Name something to do in Miami at night", "answers": [("Go to a club", 35), ("Walk on South Beach", 25), ("Eat at a late-night restaurant", 20), ("Watch a show/concert", 10), ("Boat cruise", 10)]},
    {"question": "Name a popular Miami beach", "answers": [("South Beach", 40), ("Mid-Beach", 20), ("Haulover Beach", 15), ("Sunny Isles Beach", 12), ("Virginia Key Beach", 10), ("Bill Baggs Cape Florida", 3)]},
    {"question": "Name a Cuban influence in Miami", "answers": [("Cuban sandwich/food", 35), ("Latin music/salsa", 25), ("Spanish language", 20), ("Art Deco with Cuban flair", 10), ("Cigars", 10)]},
    {"question": "Name a famous Miami landmark", "answers": [("Art Deco District", 30), ("Vizcaya Museum", 25), ("Wynwood Walls", 20), ("Bayside Marketplace", 15), ("Little Havana", 10)]},
    {"question": "Name something people complain about in Miami", "answers": [("Traffic", 35), ("Heat/humidity", 25), ("High prices", 20), ("Tourists", 10), ("Hurricanes", 10)]},
    {"question": "Name a popular Miami festival/event", "answers": [("Art Basel", 30), ("Ultra Music Festival", 25), ("Calle Ocho Festival", 20), ("Miami Open (Tennis)", 15), ("South Beach Wine & Food", 10)]},
    {"question": "Name a reason people move to Miami", "answers": [("Beaches/weather", 35), ("No state income tax", 25), ("Nightlife/culture", 20), ("Job opportunities", 10), ("Diversity", 10)]},
    {"question": "Name a Miami neighborhood", "answers": [("South Beach", 35), ("Wynwood", 25), ("Little Havana", 20), ("Brickell", 10), ("Coconut Grove", 10)]},
    {"question": "Name something associated with Miami Vice", "answers": [("Pastel suits", 30), ("Fast cars", 25), ("Drug wars", 20), ("Don Johnson", 15), ("Crockett and Tubbs", 10)]},
    {"question": "Name a popular Miami drink (non-alcoholic)", "answers": [("Cuban coffee / cafecito", 35), ("Fresh coconut water", 25), ("Mango smoothie", 20), ("Materva / yerba mate soda", 10), ("Jupiña / pineapple soda", 10)]},
    {"question": "Name a Miami animal/wildlife sight", "answers": [("Alligators / Everglades", 35), ("Manatees", 25), ("Iguanas", 20), ("Dolphins", 10), ("Peacocks", 10)]},
    {"question": "Name a way to beat the Miami heat", "answers": [("Swim in the ocean/pool", 35), ("Air conditioning", 25), ("Drink cold beverages", 20), ("Wear light clothes/less clothes", 10), ("Visit malls", 10)]},
    {"question": "Name a Miami fashion item", "answers": [("Bikini/swimsuit", 35), ("Sunglasses", 25), ("Linen shirt", 20), ("Flip-flops", 10), ("Gold chains", 10)]},
    {"question": "Name a popular Miami fruit", "answers": [("Mango", 35), ("Avocado", 25), ("Key lime", 20), ("Guava", 10), ("Coconut", 10)]},
    {"question": "Name something overheard in Miami", "answers": [("Spanish phrases", 35), ("Dale! / Pitbull slang", 25), ("Traffic complaints", 20), ("Party invites", 10), ("Weather talk", 10)]},
    {"question": "Name a Miami transportation method", "answers": [("Car", 35), ("Scooter/e-bike", 25), ("Metrorail", 20), ("Boat/yacht", 10), ("Trolley", 10)]},
    {"question": "Name a reason Miami is called 'Magic City'", "answers": [("Nightlife/parties", 35), ("Beaches/sunshine", 25), ("Diversity/culture", 20), ("Growth/boom", 10), ("Celebrity appeal", 10)]}
]

class FamilyFeudGame:
    def __init__(self):
        # Select 15 random questions for this session
        self.game_questions = random.sample(questions_data, 15)

        self.question_index = 0
        self.team_a_score = 0
        self.team_b_score = 0
        self.current_round_points = 0
        self.strikes = 0
        self.current_team = "A" # "A" or "B"
        self.revealed = []
        self.steal_mode = False
        self.game_over = False
        self.game_over = False
        self.round_over = False
        self.face_off_mode = True

        # Init UI
        self.setup_board_window()
        self.setup_control_window()
        
        # Animation States
        self.display_score_a = 0
        self.display_score_b = 0
        self.display_pot = 0
        
        # Start
        self.load_question()

    def setup_board_window(self):
        self.board = tk.Tk()
        self.board.title("Family Feud Board")
        # Fullscreen on external display usually requires geometry management
        # Here we default to fullscreen on primary, user can drag.
        self.board.geometry("800x600") 
        self.board.configure(bg='#00008B') # Dark Blue
        self.board.bind("<F11>", self.toggle_fullscreen)
        self.board.bind("<Escape>", self.end_fullscreen)

        # Styles
        self.font_q = ("Arial", 36, "bold")
        self.font_ans = ("Arial", 28, "bold")
        self.font_score = ("Arial", 24, "bold")
        self.font_strike = ("Arial", 100, "bold")
        self.font_big_strike = ("Arial", 200, "bold") # New font for big X
        self.fg_color = "white"
        self.bg_color = "#00008B"

        # Widgets
        self.top_frame = tk.Frame(self.board, bg=self.bg_color)
        self.top_frame.pack(fill='both', expand=True, padx=20, pady=20)

        self.lbl_question = tk.Label(self.top_frame, text="Welcome to Family Feud!", font=self.font_q, bg=self.bg_color, fg=self.fg_color, wraplength=760)
        self.lbl_question.pack(pady=20)

        self.answers_frame = tk.Frame(self.top_frame, bg=self.bg_color)
        self.answers_frame.pack(fill='both', expand=True)

        self.lbl_answers = []
        self.answer_frames = [] # Keep track of frames for flip animation
        for i in range(8): # Max 8 answers just in case
            frm = tk.Frame(self.answers_frame, bg="black", bd=2, relief="raised")
            frm.pack(fill='x', padx=50, pady=5)
            self.answer_frames.append(frm)
            
            lbl = tk.Label(frm, text="", font=self.font_ans, bg="#00008B", fg=self.fg_color, anchor="w", width=40)
            lbl.pack(fill='both', padx=5, pady=5)
            self.lbl_answers.append(lbl)

        self.strikes_frame = tk.Frame(self.board, bg=self.bg_color, height=150)
        self.strikes_frame.pack(fill='x', side='bottom', pady=20)
        
        self.lbl_strikes = []
        for i in range(3):
            lbl = tk.Label(self.strikes_frame, text="", font=self.font_strike, bg=self.bg_color, fg='red')
            lbl.pack(side='left', expand=True)
            self.lbl_strikes.append(lbl)

        self.score_frame = tk.Frame(self.board, bg=self.bg_color)
        self.score_frame.pack(side='bottom', fill='x', pady=10)
        
        self.lbl_score_a = tk.Label(self.score_frame, text="Team A: 0", font=self.font_score, bg=self.bg_color, fg=self.fg_color)
        self.lbl_score_a.pack(side='left', padx=50)
        
        self.lbl_pot = tk.Label(self.score_frame, text="Pot: 0", font=self.font_score, bg=self.bg_color, fg="yellow")
        self.lbl_pot.pack(side='left', expand=True)

        self.lbl_score_b = tk.Label(self.score_frame, text="Team B: 0", font=self.font_score, bg=self.bg_color, fg=self.fg_color)
        self.lbl_score_b.pack(side='right', padx=50)

        # Big Strike Overlay (initially hidden)
        self.lbl_big_strike = tk.Label(self.board, text="X", font=self.font_big_strike, bg=self.bg_color, fg="red")
        # Don't pack it yet, we place it when needed


    def setup_control_window(self):
        self.control = tk.Toplevel()
        self.control.title("Host Control")
        self.control.geometry("500x400")
        self.control.configure(bg='black')

        c_font = ("Arial", 14)
        
        self.lbl_c_info = tk.Label(self.control, text="Info", font=c_font, bg='black', fg='white')
        self.lbl_c_info.pack(pady=10)

        tk.Label(self.control, text="Answer Input:", bg='black', fg='white').pack()
        self.entry_input = tk.Entry(self.control, font=("Arial", 18))
        self.entry_input.pack(pady=5, fill='x', padx=20)
        self.entry_input.bind("<Return>", self.process_answer)
        self.entry_input.focus_set()

        self.btn_frame = tk.Frame(self.control, bg='black')
        self.btn_frame.pack(pady=10)

        tk.Button(self.btn_frame, text="CORRECT (Reveal)", command=self.manual_correct, bg='green').grid(row=0, column=0, padx=5)
        tk.Button(self.btn_frame, text="WRONG (Strike)", command=self.manual_wrong, bg='red').grid(row=0, column=1, padx=5)

        tk.Label(self.control, text="Game Controls:", bg='black', fg='gray').pack(pady=(20,5))
        
        self.btn_play_pass = tk.Button(self.control, text="Switch Team (Play/Pass)", command=self.switch_team)
        self.btn_play_pass.pack(pady=2)

        self.btn_steal = tk.Button(self.control, text="START STEAL (3 Strikes)", command=self.start_steal, bg='orange')
        self.btn_steal.pack(pady=2)

        self.btn_next = tk.Button(self.control, text="Next Question / Round", command=self.next_question)
        self.btn_next.pack(pady=10)

        # Host Cheat Sheet
        tk.Label(self.control, text="--- Host Answer Key ---", bg='black', fg='gray').pack()
        self.host_answer_frame = tk.Frame(self.control, bg='black')
        self.host_answer_frame.pack(fill='both', expand=True, padx=10)
        self.lbl_host_answers = []
        for i in range(8):
            l = tk.Label(self.host_answer_frame, text="", bg='black', fg='gray', font=("Arial", 10))
            l.pack(anchor='w')
            self.lbl_host_answers.append(l)

    def toggle_fullscreen(self, event=None):
        self.board.attributes("-fullscreen", not self.board.attributes("-fullscreen"))

    def end_fullscreen(self, event=None):
        self.board.attributes("-fullscreen", False)

    def get_multiplier(self):
        # 15 Questions selected for the game.
        # R1-R2 (1x): Q1-Q6
        # R3-R4 (2x): Q7-Q12
        # R5 (3x): Q13-Q15
        if self.question_index < 6: return 1
        elif self.question_index < 12: return 2
        else: return 3
        
    def get_round_number(self):
        return (self.question_index // 3) + 1

    def load_question(self):
        if self.question_index >= len(self.game_questions):
            self.lbl_question.config(text="GAME OVER! Total Scores:")
            messagebox.showinfo("Game Over", f"Team A: {self.team_a_score}\nTeam B: {self.team_b_score}")
            return

        q_data = self.game_questions[self.question_index]
        self.current_answers = q_data['answers']
        self.revealed = [False] * len(self.current_answers)
        self.strikes = 0
        self.current_round_points = 0
        self.steal_mode = False
        self.steal_mode = False
        self.round_over = False
        self.face_off_mode = True

        # update UI
        mult = self.get_multiplier()
        self.lbl_question.config(text=f"Round {self.get_round_number()} ({mult}x): {q_data['question']}")
        
        # Hide answers
        for i, lbl in enumerate(self.lbl_answers):
            # Reset color
            lbl.config(bg=self.bg_color, fg=self.fg_color)
            
            if i < len(self.current_answers):
                lbl.config(text=f"{i+1}. ______________________")
            else:
                lbl.config(text="")
        
        # Reset strikes
        for lbl in self.lbl_strikes:
            lbl.config(text="")

        # Update Host Key
        for i, lbl in enumerate(self.lbl_host_answers):
            if i < len(self.current_answers):
                txt, pts = self.current_answers[i]
                lbl.config(text=f"{i+1}. {txt} ({pts})", fg='gray')
            else:
                lbl.config(text="")

        self.update_scores_ui()
        self.update_control_info()

    def update_scores_ui(self):
        # We want to animate from current display value to target value
        self.animate_int_value(self.lbl_score_a, self.display_score_a, self.team_a_score, "Team A: ", "display_score_a")
        self.display_score_a = self.team_a_score
        
        self.animate_int_value(self.lbl_score_b, self.display_score_b, self.team_b_score, "Team B: ", "display_score_b")
        self.display_score_b = self.team_b_score

        self.animate_int_value(self.lbl_pot, self.display_pot, self.current_round_points, "POT: ", "display_pot")
        self.display_pot = self.current_round_points
    
    def animate_int_value(self, label_widget, start_val, end_val, prefix, attr_name):
        # Simple recursive animation
        if start_val == end_val:
            label_widget.config(text=f"{prefix}{end_val}")
            return
        
        step = 1 if end_val > start_val else -1
        # Faster if difference is big
        diff = abs(end_val - start_val)
        if diff > 50: step *= 5
        elif diff > 20: step *= 2
        
        next_val = start_val + step
        # Check overshoot
        if (step > 0 and next_val > end_val) or (step < 0 and next_val < end_val):
            next_val = end_val
            
        label_widget.config(text=f"{prefix}{next_val}")
        
        # Update internal tracking if needed, or just rely on recursing
        # We passed attr_name just in case but we are just updating the widget text visually
        # The actual state is stored in self.display_X
        
        self.board.after(20, lambda: self.animate_int_value(label_widget, next_val, end_val, prefix, attr_name))

    def update_control_info(self):
        info = f"Q{self.question_index+1} | In Control: Team {self.current_team} | Strikes: {self.strikes}/3"
        if self.face_off_mode:
            info = f"Q{self.question_index+1} | FACE OFF | Waiting for first correct answer..."
        elif self.steal_mode:
            info += " [STEAL MODE]"
        self.lbl_c_info.config(text=info)

    def reveal_answer(self, index):
        if self.revealed[index]: return
        self.revealed[index] = True
        
        ans_text, points = self.current_answers[index]
        mult = self.get_multiplier()
        total_points = points * mult
        
        if not self.round_over:
            self.current_round_points += total_points
        # self.lbl_answers[index].config(text=f"{index+1}. {ans_text.upper()}  -  {points}")
        self.animate_reveal(index, ans_text, points)
        
        # Mark as revealed on host
        if index < len(self.lbl_host_answers):
             self.lbl_host_answers[index].config(fg='green')

        # Check if all revealed
        if not self.round_over and all(self.revealed):
            # End of question, bank points to current team
            if self.current_team == "A":
                self.team_a_score += self.current_round_points
            else:
                self.team_b_score += self.current_round_points
            self.current_round_points = 0
            
            # Delay the round over message slightly so animation finishes
            self.board.after(2000, lambda: messagebox.showinfo("Round Over", f"All answers revealed! Points go to Team {self.current_team}."))
            
        self.update_scores_ui() # This will animate the pot

    def animate_reveal(self, index, text, points):
        lbl = self.lbl_answers[index]
        full_text = f"{index+1}. {text.upper()}"
        final_text = f"{full_text}  -  {points}"
        
        # Flash color
        lbl.config(bg="#4169E1", fg="white") # Royal Blue highlight
        
        # Typewriter effect for answer text
        def type_chars(current_len):
            if current_len <= len(full_text):
                lbl.config(text=full_text[:current_len])
                self.board.after(30, lambda: type_chars(current_len + 1))
            else:
                # Finished typing text, pause then show points
                self.board.after(500, show_points)
        
        def show_points():
             lbl.config(text=final_text)
             # Flash again
             lbl.config(bg="#32CD32") # Lime Green for completion? Or just stick to Blue
             self.board.after(300, lambda: lbl.config(bg="#4169E1")) # Back to Royal Blue

        type_chars(0)

    def add_strike(self):
        self.strikes += 1
        if self.strikes <= 3:
            self.lbl_strikes[self.strikes-1].config(text="X")
        
        # Trigger visual animation
        self.animate_strike()
        self.board.bell()
        
        if self.strikes == 3 or (self.steal_mode and self.strikes >= 1):
            if not self.steal_mode:
                messagebox.showwarning("3 Strikes!", "Three Strikes! Opposing team can STEAL!")
            else:
                # Steal failed
                messagebox.showinfo("Steal Failed", "Wrong answer on steal! Points go to original team.")
                self.end_round_steal_fail()

        self.update_control_info()
    
    def animate_strike(self):
        # Center the big X
        self.lbl_big_strike.place(relx=0.5, rely=0.5, anchor='center')
        
        def toggle_off():
            self.lbl_big_strike.place_forget()
            
        def toggle_on():
            self.lbl_big_strike.place(relx=0.5, rely=0.5, anchor='center')
            self.board.after(300, toggle_off)

        # Flash it: On -> Off -> On -> Off
        self.board.after(100, toggle_off)
        self.board.after(200, toggle_on)

    def process_answer(self, event=None):
        guess = self.entry_input.get().strip()
        self.entry_input.delete(0, 'end')
        if not guess: return

        # Check match
        matched_index = -1
        import re
        
        def normalize(text):
            return re.sub(r'[^a-z0-9\s]', '', text.lower())

        clean_guess = normalize(guess)
        guess_tokens = set(clean_guess.split())

        for i, (ans_text, val) in enumerate(self.current_answers):
            if not self.revealed[i]:
                # 1. Exact/Substring logic
                # Clean answer for better matching
                clean_ans = normalize(ans_text)
                
                # Direct substring match (very loose)
                # "pie" in "key lime pie" -> True
                if clean_guess in clean_ans or clean_ans in clean_guess:
                    matched_index = i
                    break
                
                # 2. Token overlap (handles "eat out" vs "going out to eat")
                # If all significant words in guess are in the answer
                ans_tokens = set(clean_ans.split())
                # Filter out very common short words if needed, but for now strict subset is good
                if guess_tokens and guess_tokens.issubset(ans_tokens):
                    matched_index = i
                    break
                
                # 3. Handle slash variations specifically
                parts = ans_text.lower().split('/')
                found_part = False
                for p in parts:
                    clean_p = normalize(p)
                    if clean_guess in clean_p or clean_p in clean_guess:
                        found_part = True
                        break
                if found_part:
                    matched_index = i
                    break

                # 4. Fuzzy backup (Levenshtein ratio)
                if difflib.SequenceMatcher(None, clean_guess, clean_ans).ratio() > 0.65:
                    matched_index = i
                    break
        
        if matched_index != -1:
            # Correct
            if self.face_off_mode:
                self.reveal_answer(matched_index)
                # Ask who won the face off
                if messagebox.askyesno("Face Off Winner", "Did TEAM A get this answer? (Yes for A, No for B)"):
                    self.current_team = "A"
                else:
                    self.current_team = "B"
                self.face_off_mode = False
                self.update_control_info()
            
            elif self.steal_mode:
                # Steal success
                self.reveal_answer(matched_index)
                # Ask if they want to play or take the points
                if messagebox.askyesno("Steal Success!", "Team successfully stole! Do they want to CONTINUE playing? (Yes to Play, No to End Round)"):
                    # Continue playing
                    self.steal_mode = False
                    self.strikes = 0
                    # self.current_team is already set to the stealing team because end_round_steal_success normally gives points to 'current_team's pot logic'
                    # But wait, in start_steal we switched current_team to the thief.
                    # So self.current_team is the thieves.
                    
                    # Clear strikes visual
                    for lbl in self.lbl_strikes: lbl.config(text="")
                    self.update_control_info()
                else:
                     self.end_round_steal_success()
            else:
                self.reveal_answer(matched_index)
        else:
            # Wrong
            if not self.face_off_mode:
                 self.add_strike()
            else:
                 # Just a visual cue or small bell for face off miss?
                 self.board.bell()

    def manual_correct(self):
        # Allow host to reveal a specific answer if fuzzy match fails
        # Ask which index
        try:
            val = self.entry_input.get().strip()
            if val.isdigit():
                idx = int(val) - 1
                if 0 <= idx < len(self.current_answers):
                    if self.steal_mode:
                        self.reveal_answer(idx)
                        self.end_round_steal_success()
                    else:
                        self.reveal_answer(idx)
                    self.entry_input.delete(0, 'end')
            else:
                messagebox.showinfo("Manual Correct", "Type the answer number (1-N) in the box and click Correct.")
        except:
            pass

    def manual_wrong(self):
        self.add_strike()

    def start_steal(self):
        # Switch team for 1 guess
        self.steal_mode = True
        self.current_team = "B" if self.current_team == "A" else "A"
        self.strikes = 0 # Visual strikes for steal attempt? Usually 1 strike ends it.
        # But we want to show 3 Xs from before?
        # Actually in TV, the 3 Xs stay, then if providing wrong answer, it's over.
        # I'll clear strikes for the UI to be clean or keep them?
        # Let's keep them and maybe add a 4th or just handle logic.
        self.update_control_info()
        messagebox.showinfo("Steal Mode", f"Team {self.current_team} has ONE chance to steal!")

    def reveal_remaining_answers(self):
        self.round_over = True
        for i in range(len(self.current_answers)):
            if not self.revealed[i]:
                self.reveal_answer(i)

    def end_round_steal_success(self):
        # Stealing team gets POT + points from the answer they just got (already added in reveal_answer's current_round_points)
        # So we just assign current_round_points to current_team (the stealer)
        if self.current_team == "A":
            self.team_a_score += self.current_round_points
        else:
            self.team_b_score += self.current_round_points
        
        self.current_round_points = 0
        self.update_scores_ui()
        messagebox.showinfo("Steal Success!", f"Team {self.current_team} stole the points!")
        self.reveal_remaining_answers()

    def end_round_steal_fail(self):
        # Original team keeps the pot
        # We need to know who the original team was
        original_team = "B" if self.current_team == "A" else "A"
        
        if original_team == "A":
            self.team_a_score += self.current_round_points
        else:
            self.team_b_score += self.current_round_points
        
        self.current_round_points = 0
        self.update_scores_ui()
        self.reveal_remaining_answers()
        
    def switch_team(self):
        self.current_team = "B" if self.current_team == "A" else "A"
        self.update_control_info()

    def next_question(self):
        self.question_index += 1
        # Default starting team logic? usually alternates.
        # For simplicity, let's keep current or host toggles.
        self.current_team = "A" 
        self.load_question()

if __name__ == "__main__":
    game = FamilyFeudGame()
    game.board.mainloop()
