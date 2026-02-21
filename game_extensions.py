"""
HOME/DARKSEC - Game Extensions
New features: Email, News, Forum, Rivals, Equipment, Achievements
Add these methods to the Game class in home_darksec.py
"""

def show_status_bar(self):
    """Display status bar at top of screen"""
    heat_color = Colors.ERROR if self.player.heat >= 80 else Colors.WARNING if self.player.heat >= 50 else Colors.SUCCESS
    heat_bar = f"{heat_color}{'█' * (self.player.heat // 10)}{'░' * (10 - self.player.heat // 10)}{Colors.RESET}"

    status = f"{Colors.DIM}[{Colors.RESET}"
    status += f"{Colors.ACCENT}LVL{Colors.RESET} {self.player.level} | "
    status += f"{Colors.SUCCESS}¤{Colors.RESET}{self.player.credits} | "
    status += f"{Colors.HEADER}REP{Colors.RESET} {self.player.reputation} | "
    status += f"{Colors.SYSTEM}HEAT{Colors.RESET} {heat_bar}"
    status += f"{Colors.DIM}]{Colors.RESET}"

    print(f"\n{status}\n")

def show_emails(self):
    """Show email inbox"""
    Terminal.clear()
    Terminal.print_header("EMAIL INBOX")

    if not self.emails:
        print(f"{Colors.SYSTEM}No messages.{Colors.RESET}\n")
        input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
        Terminal.clear()
        return

    for i, email in enumerate(self.emails, 1):
        status = f"{Colors.SUCCESS}[NEW]{Colors.RESET}" if not email['read'] else f"{Colors.DIM}[READ]{Colors.RESET}"
        print(f"{Colors.ACCENT}{i}.{Colors.RESET} {status} From: {email['from']} - {email['subject']}")

    print(f"{Colors.ACCENT}0.{Colors.RESET} Back\n")

    choice = input(f"{Colors.ACCENT}Select email:{Colors.RESET} ").strip()

    try:
        choice_num = int(choice)
        if choice_num == 0:
            Terminal.clear()
            return
        elif 1 <= choice_num <= len(self.emails):
            email = self.emails[choice_num - 1]
            email['read'] = True

            Terminal.clear()
            Terminal.print_box([
                f"FROM: {email['from']}",
                f"SUBJECT: {email['subject']}",
                f"TIME: {email['timestamp']}",
                "",
                email['body']
            ], Colors.ACCENT)

            input(f"\n{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
            self.show_emails()  # Return to inbox
    except:
        Terminal.clear()

def add_news(self, headline: str, content: str):
    """Add news article"""
    self.news_feed.insert(0, {
        'headline': headline,
        'content': content,
        'timestamp': f"Day {self.player.total_missions + 1}"
    })

def show_news_feed(self):
    """Show news feed"""
    Terminal.clear()
    Terminal.print_header("DARKNET NEWS WIRE")

    if not self.news_feed:
        print(f"{Colors.SYSTEM}No recent news.{Colors.RESET}\n")
        input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
        Terminal.clear()
        return

    for i, news in enumerate(self.news_feed[:10], 1):  # Show last 10
        print(f"{Colors.ACCENT}{i}.{Colors.RESET} {news['headline']} {Colors.DIM}({news['timestamp']}){Colors.RESET}")

    print(f"{Colors.ACCENT}0.{Colors.RESET} Back\n")

    choice = input(f"{Colors.ACCENT}Select article:{Colors.RESET} ").strip()

    try:
        choice_num = int(choice)
        if choice_num == 0:
            Terminal.clear()
            return
        elif 1 <= choice_num <= min(10, len(self.news_feed)):
            news = self.news_feed[choice_num - 1]

            Terminal.clear()
            Terminal.print_box([
                f"{news['headline']}",
                "",
                f"{Colors.DIM}{news['timestamp']}{Colors.RESET}",
                "",
                news['content']
            ], Colors.WARNING)

            input(f"\n{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
            self.show_news_feed()  # Return to feed
    except:
        Terminal.clear()

def dark_web_forum(self):
    """Dark web forum interface"""
    Terminal.clear()
    Terminal.print_header("DARK WEB FORUM - /hax/")

    npcs = [
        ("The Architect", "Our mysterious benefactor", Colors.ACCENT),
        ("OldGuard_1997", "Veteran hacker from the 90s", Colors.DIM),
        ("SkriptK1ddie", "Annoying but enthusiastic newbie", Colors.WARNING),
        ("FedHoneypot_Real", "Definitely not a fed", Colors.ERROR)
    ]

    print(f"{Colors.SYSTEM}Active Users:{Colors.RESET}\n")

    for i, (name, desc, color) in enumerate(npcs, 1):
        print(f"{color}{i}. {name}{Colors.RESET} - {Colors.DIM}{desc}{Colors.RESET}")

    print(f"{Colors.ACCENT}0.{Colors.RESET} Leave Forum\n")

    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

    if choice == "1":
        self.talk_to_architect()
    elif choice == "2":
        self.talk_to_oldguard()
    elif choice == "3":
        self.talk_to_skriptkiddie()
    elif choice == "4":
        self.talk_to_fed()
    else:
        Terminal.clear()

def talk_to_architect(self):
    """Conversation with The Architect"""
    Terminal.clear()
    Terminal.print_header("PRIVATE MESSAGE - The Architect")

    dialogue = random.choice([
        "Your progress has been noted. Keep pushing forward.",
        "The corporations are watching. Increase your stealth.",
        "I have a special mission coming up. Prove yourself worthy.",
        f"Impressive work, {self.player.handle}. You're becoming quite skilled."
    ])

    print(f"{Colors.ACCENT}The Architect:{Colors.RESET} {dialogue}\n")
    input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
    self.dark_web_forum()

def talk_to_oldguard(self):
    """Conversation with OldGuard"""
    Terminal.clear()
    Terminal.print_header("PRIVATE MESSAGE - OldGuard_1997")

    tips = [
        "Back in my day, we had to hack uphill both ways. Kids these days with your GUIs...",
        "Pro tip: Always encrypt your traffic. The feds are everywhere.",
        "Remember: The best hack is the one that's never detected.",
        "Lower port numbers = older services = more vulnerabilities. Never forget that."
    ]

    print(f"{Colors.DIM}OldGuard_1997:{Colors.RESET} {random.choice(tips)}\n")
    input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
    self.dark_web_forum()

def talk_to_skriptkiddie(self):
    """Conversation with SkriptK1ddie"""
    Terminal.clear()
    Terminal.print_header("PRIVATE MESSAGE - SkriptK1ddie")

    dialogue = random.choice([
        "YO CAN U TEACH ME 2 HAX??? I WANNA BE L33T LIKE U!!!",
        "i downloaded this cool .exe from a torrent site, should i run it???",
        "HOW DO I HACK THE MAINFRAME???",
        "bro check out my new ASCII art skull its so h4x0r"
    ])

    print(f"{Colors.WARNING}SkriptK1ddie:{Colors.RESET} {dialogue}\n")

    print(f"{Colors.ACCENT}1.{Colors.RESET} Give advice")
    print(f"{Colors.ACCENT}2.{Colors.RESET} Ignore\n")

    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

    if choice == "1":
        self.player.moral_alignment += 5
        print(f"\n{Colors.SUCCESS}+5 Moral Alignment (Ethical){Colors.RESET}")
        time.sleep(1)

    self.dark_web_forum()

def talk_to_fed(self):
    """Conversation with definitely-not-a-fed"""
    Terminal.clear()
    Terminal.print_header("PRIVATE MESSAGE - FedHoneypot_Real")

    print(f"{Colors.ERROR}FedHoneypot_Real:{Colors.RESET} Hey fellow hacker! Want to buy some illegal zero-days? Totally legit, not a trap at all!\n")

    print(f"{Colors.ACCENT}1.{Colors.RESET} Report to forum mods")
    print(f"{Colors.ACCENT}2.{Colors.RESET} Play along")
    print(f"{Colors.ACCENT}3.{Colors.RESET} Leave\n")

    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

    if choice == "1":
        print(f"\n{Colors.SUCCESS}User FedHoneypot_Real has been banned by moderators.{Colors.RESET}")
        self.player.reputation += 10
        self.player.check_achievement("fed_hunter", "Fed Hunter", "Identified a federal honeypot")
        time.sleep(2)
    elif choice == "2":
        print(f"\n{Colors.WARNING}That was risky. Heat +10{Colors.RESET}")
        self.player.add_heat(10)
        time.sleep(2)

    self.dark_web_forum()

def show_rivals(self):
    """Show rival hacker leaderboard"""
    Terminal.clear()
    Terminal.print_header("RIVAL HACKERS - LEADERBOARD")

    # Update rival stats
    for rival in self.rival_hackers:
        rival['reputation'] += random.randint(-5, 15)
        rival['reputation'] = max(0, rival['reputation'])

    # Add player to list for ranking
    all_hackers = self.rival_hackers + [{
        'name': f"{self.player.handle} (YOU)",
        'level': self.player.level,
        'reputation': self.player.reputation,
        'specialty': 'All-Around',
        'active_bounties': sum(1 for m in self.missions if m.completed)
    }]

    # Sort by reputation
    all_hackers.sort(key=lambda x: x['reputation'], reverse=True)

    print(f"{Colors.SYSTEM}Top Hackers in the Network:{Colors.RESET}\n")

    for i, hacker in enumerate(all_hackers, 1):
        color = Colors.SUCCESS if "(YOU)" in hacker['name'] else Colors.DIM
        rank_icon = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."

        print(f"{rank_icon} {color}{hacker['name']}{Colors.RESET}")
        print(f"   Level: {hacker['level']} | Rep: {hacker['reputation']} | Specialty: {hacker['specialty']}")
        print(f"   Bounties Completed: {hacker['active_bounties']}\n")

    input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
    Terminal.clear()

def lay_low(self):
    """Reduce heat by laying low"""
    Terminal.clear()
    Terminal.print_header("LAY LOW")

    if self.player.heat == 0:
        print(f"{Colors.SUCCESS}You're not being tracked. No need to lay low.{Colors.RESET}\n")
        input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
        Terminal.clear()
        return

    print(f"{Colors.SYSTEM}Current Heat: {self.player.heat}/100{Colors.RESET}\n")
    print(f"{Colors.WARNING}Laying low will reduce heat but costs time and credits.{Colors.RESET}\n")

    print(f"{Colors.ACCENT}1.{Colors.RESET} Use VPN (¤500, -20 heat)")
    print(f"{Colors.ACCENT}2.{Colors.RESET} Change identity (¤1500, -50 heat)")
    print(f"{Colors.ACCENT}3.{Colors.RESET} Go offline (¤3000, -100 heat)")
    print(f"{Colors.ACCENT}0.{Colors.RESET} Cancel\n")

    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

    options = {
        '1': (500, 20, "VPN"),
        '2': (1500, 50, "identity change"),
        '3': (3000, 100, "going offline")
    }

    if choice in options:
        cost, reduction, method = options[choice]

        if self.player.credits >= cost:
            self.player.credits -= cost
            self.player.reduce_heat(reduction)
            print(f"\n{Colors.SUCCESS}Used {method}. -¤{cost}{Colors.RESET}")
            time.sleep(2)
        else:
            print(f"\n{Colors.ERROR}Insufficient credits.{Colors.RESET}")
            time.sleep(1)

    Terminal.clear()

def settings_menu(self):
    """Settings and options menu"""
    Terminal.clear()
    Terminal.print_header("SETTINGS")

    print(f"{Colors.ACCENT}1.{Colors.RESET} Difficulty: {Colors.WARNING}{self.difficulty}{Colors.RESET}")
    print(f"{Colors.ACCENT}2.{Colors.RESET} Audio: {Colors.SUCCESS if self.audio.enabled else Colors.ERROR}{'ON' if self.audio.enabled else 'OFF'}{Colors.RESET}")
    print(f"{Colors.ACCENT}3.{Colors.RESET} Save Game")
    print(f"{Colors.ACCENT}4.{Colors.RESET} View Achievements")
    print(f"{Colors.ACCENT}0.{Colors.RESET} Back\n")

    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

    if choice == '1':
        self.change_difficulty()
    elif choice == '2':
        self.audio.toggle()
        Terminal.clear()
        self.settings_menu()
    elif choice == '3':
        self.save_game()
    elif choice == '4':
        self.show_achievements()
    else:
        Terminal.clear()

def change_difficulty(self):
    """Change game difficulty"""
    Terminal.clear()
    Terminal.print_header("SELECT DIFFICULTY")

    difficulties = [
        ("Easy", "More credits, less heat, easier minigames"),
        ("Normal", "Balanced experience (recommended)"),
        ("Hard", "Less credits, more heat, harder minigames"),
        ("Expert", "Brutal. For veteran hackers only.")
    ]

    for i, (diff, desc) in enumerate(difficulties, 1):
        current = " (CURRENT)" if diff == self.difficulty else ""
        print(f"{Colors.ACCENT}{i}.{Colors.RESET} {diff}{current}")
        print(f"   {Colors.DIM}{desc}{Colors.RESET}\n")

    print(f"{Colors.ACCENT}0.{Colors.RESET} Cancel\n")

    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

    if choice in ['1', '2', '3', '4']:
        self.difficulty = difficulties[int(choice) - 1][0]
        print(f"\n{Colors.SUCCESS}Difficulty set to: {self.difficulty}{Colors.RESET}")
        time.sleep(1)

    Terminal.clear()
    self.settings_menu()

def show_achievements(self):
    """Display achievements"""
    Terminal.clear()
    Terminal.print_header("ACHIEVEMENTS")

    all_achievements = [
        ("first_blood", "First Blood", "Complete your first mission"),
        ("millionaire", "Millionaire", "Earn ¤10,000 total"),
        ("level_10", "Elite Hacker", "Reach level 10"),
        ("perfect_run", "Perfect Run", "Complete 5 missions without failing"),
        ("ghost", "Ghost", "Complete a mission with 0 heat gained"),
        ("notorious", "Notorious", "Reach 100 reputation"),
        ("fed_hunter", "Fed Hunter", "Identify a federal honeypot"),
        ("completionist", "Completionist", "Complete all missions"),
        ("speedrunner", "Speedrunner", "Complete a mission in under 2 minutes")
    ]

    print(f"{Colors.SYSTEM}Unlocked: {len(self.player.achievements)}/{len(all_achievements)}{Colors.RESET}\n")

    for achievement_id, name, desc in all_achievements:
        if achievement_id in self.player.achievements:
            print(f"{Colors.SUCCESS}🏆 {name}{Colors.RESET}")
        else:
            print(f"{Colors.DIM}🔒 {name}{Colors.RESET}")
        print(f"   {Colors.DIM}{desc}{Colors.RESET}\n")

    input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
    self.settings_menu()
