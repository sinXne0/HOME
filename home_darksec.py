#!/usr/bin/env python3
"""
HOME/DARKSEC - A Cyberpunk Hacking Adventure
============================================
A text-based hacking game with dark tech aesthetics
"""

import os
import sys
import time
import random
import json
from typing import Dict, List, Optional
import threading
import subprocess
import platform

# Import ASCII art library
try:
    from ascii_art import *
except ImportError:
    # Fallback if ascii_art.py not found
    LOGO_MAIN = "HOME/DARKSEC"
    SKULL = ""
    HACKER_TERMINAL = ""

# Try to import colorama for cross-platform color support
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False
    # Fallback color codes
    class Fore:
        RED = CYAN = GREEN = YELLOW = MAGENTA = WHITE = LIGHTBLACK_EX = ""
    class Style:
        BRIGHT = DIM = RESET_ALL = ""

# Try to import pygame for audio
try:
    import pygame
    pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
    HAS_AUDIO = True
except:
    HAS_AUDIO = False


class Colors:
    """Terminal color scheme for dark tech aesthetic"""
    if HAS_COLOR:
        ACCENT = Fore.CYAN
        SUCCESS = Fore.GREEN
        ERROR = Fore.RED
        WARNING = Fore.YELLOW
        HEADER = Fore.MAGENTA
        DIM = Style.DIM
        BRIGHT = Style.BRIGHT
        RESET = Style.RESET_ALL
        SYSTEM = Fore.LIGHTBLACK_EX
    else:
        ACCENT = SUCCESS = ERROR = WARNING = HEADER = DIM = BRIGHT = RESET = SYSTEM = ""


class AudioPlayer:
    """Background music player with real audio files and sound effects"""

    TRACKS = {
        'menu': {'name': 'Dark Ambient', 'file': 'sounds/menu_music.wav', 'tempo': 'slow', 'intensity': 'low'},
        'mission': {'name': 'Cyber Tension', 'file': 'sounds/tension.wav', 'tempo': 'medium', 'intensity': 'medium'},
        'hacking': {'name': 'Digital Breach', 'file': 'sounds/hacking_loop.wav', 'tempo': 'fast', 'intensity': 'high'},
        'success': {'name': 'Victory Pulse', 'file': 'sounds/victory.wav', 'tempo': 'fast', 'intensity': 'medium'},
        'danger': {'name': 'Red Alert', 'file': 'sounds/alert.wav', 'tempo': 'fast', 'intensity': 'high'}
    }

    SOUND_EFFECTS = {
        'typing': 'sounds/typing.wav',
        'beep': 'sounds/beep.wav',
        'beep_low': 'sounds/beep_low.wav',
        'beep_high': 'sounds/beep_high.wav',
        'alert': 'sounds/alert.wav',
        'success': 'sounds/success.wav',
        'error': 'sounds/error.wav',
        'glitch': 'sounds/glitch.wav'
    }

    def __init__(self):
        self.current_track = None
        self.enabled = True
        self.visualizer_thread = None
        self.stop_visualizer = False
        self.has_audio = HAS_AUDIO
        self.sound_cache = {}
        self.music_cache = {}
        self.current_music = None

        if self.has_audio:
            self.load_audio_files()

    def load_audio_files(self):
        """Load WAV files into pygame"""
        if not self.has_audio:
            return

        try:
            # Load sound effects
            for name, filepath in self.SOUND_EFFECTS.items():
                if os.path.exists(filepath):
                    self.sound_cache[name] = pygame.mixer.Sound(filepath)

            # Load music tracks
            for track_name, info in self.TRACKS.items():
                filepath = info.get('file', '')
                if os.path.exists(filepath):
                    self.music_cache[track_name] = filepath

            print(f"{Colors.DIM}[Audio] Loaded {len(self.sound_cache)} sound effects, {len(self.music_cache)} music tracks{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.DIM}[Audio] Could not load audio files: {e}{Colors.RESET}")

    def play(self, track_name: str, loop=False):
        """Play background music track"""
        if not self.enabled or not self.has_audio:
            return

        # Stop current track
        if self.current_music:
            try:
                pygame.mixer.music.stop()
            except:
                pass

        if track_name in self.music_cache:
            self.current_track = track_name
            track_info = self.TRACKS[track_name]

            # Show now playing
            print(f"\n{Colors.DIM}♫ Now Playing: {track_info['name']} ♫{Colors.RESET}")

            # Play music file
            try:
                pygame.mixer.music.load(self.music_cache[track_name])
                pygame.mixer.music.set_volume(0.6)
                pygame.mixer.music.play(loops=-1 if loop else 0)
                self.current_music = track_name
            except Exception as e:
                pass

    def play_sound(self, sound_name: str):
        """Play a sound effect"""
        if not self.enabled or not self.has_audio:
            return

        if sound_name in self.sound_cache:
            try:
                self.sound_cache[sound_name].play()
            except:
                pass

    def show_visualizer(self, duration: float = 2.0):
        """Show ASCII audio visualizer"""
        if not self.enabled or not self.current_track:
            return

        track_info = self.TRACKS.get(self.current_track, {})
        tempo = track_info.get('tempo', 'medium')
        intensity = track_info.get('intensity', 'medium')

        # Set parameters based on track
        speed = {'slow': 0.15, 'medium': 0.08, 'fast': 0.04}[tempo]
        max_height = {'low': 8, 'medium': 12, 'high': 16}[intensity]

        bars = 20
        heights = [random.randint(1, max_height) for _ in range(bars)]

        iterations = int(duration / speed)

        for _ in range(iterations):
            # Update heights with smooth animation
            for i in range(bars):
                change = random.randint(-2, 2)
                heights[i] = max(1, min(max_height, heights[i] + change))

            # Draw visualizer
            visualizer_line = f"{Colors.ACCENT}"
            for height in heights:
                bar_char = '█' if height > max_height * 0.7 else '▓' if height > max_height * 0.4 else '░'
                visualizer_line += bar_char * (height // 2)
                visualizer_line += ' '

            visualizer_line += Colors.RESET

            # Print on same line
            sys.stdout.write(f'\r{Colors.DIM}♫{Colors.RESET} {visualizer_line}')
            sys.stdout.flush()
            time.sleep(speed)

        sys.stdout.write('\r' + ' ' * 120 + '\r')  # Clear line
        sys.stdout.flush()

    def stop(self):
        """Stop current playback"""
        self.stop_visualizer = True
        if self.visualizer_thread:
            self.visualizer_thread = None
        self.current_track = None

        if self.has_audio:
            try:
                pygame.mixer.music.stop()
            except:
                pass

    def toggle(self):
        """Toggle audio on/off"""
        self.enabled = not self.enabled
        if not self.enabled:
            self.stop()
        return self.enabled


class Terminal:
    """Enhanced terminal display with effects"""

    @staticmethod
    def clear():
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def type_text(text: str, delay: float = 0.03, color: str = ""):
        """Simulate typing effect"""
        for char in text:
            sys.stdout.write(color + char)
            sys.stdout.flush()
            time.sleep(delay)
        print(Colors.RESET)

    @staticmethod
    def glitch_text(text: str, intensity: int = 3):
        """Create glitch effect on text"""
        glitch_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?~`"
        result = list(text)

        for _ in range(intensity):
            pos = random.randint(0, len(result) - 1)
            result[pos] = random.choice(glitch_chars)

        return ''.join(result)

    @staticmethod
    def print_header(text: str):
        """Print stylized header"""
        width = len(text) + 4
        print(f"\n{Colors.ACCENT}{Colors.BRIGHT}{'═' * width}")
        print(f"║ {text} ║")
        print(f"{'═' * width}{Colors.RESET}\n")

    @staticmethod
    def print_box(lines: List[str], color: str = Colors.ACCENT):
        """Print text in a box"""
        if not lines:
            return

        max_width = max(len(line) for line in lines)

        print(f"{color}╔{'═' * (max_width + 2)}╗")
        for line in lines:
            padding = max_width - len(line)
            print(f"║ {line}{' ' * padding} ║")
        print(f"╚{'═' * (max_width + 2)}╝{Colors.RESET}")

    @staticmethod
    def loading_bar(duration: float = 2.0, text: str = "LOADING"):
        """Display animated loading bar"""
        width = 40
        for i in range(width + 1):
            progress = i / width
            filled = int(width * progress)
            bar = '█' * filled + '░' * (width - filled)
            percent = int(progress * 100)

            sys.stdout.write(f'\r{Colors.ACCENT}{text}: [{bar}] {percent}%{Colors.RESET}')
            sys.stdout.flush()
            time.sleep(duration / width)
        print()

    @staticmethod
    def matrix_effect(lines: int = 20, duration: float = 1.0):
        """Brief matrix-style falling code effect"""
        width = 80

        for _ in range(lines):
            line = ''.join(random.choice('01') for _ in range(width))
            print(f"{Colors.SUCCESS}{Colors.DIM}{line}{Colors.RESET}")
            time.sleep(duration / lines)


class Player:
    """Player character with stats and inventory"""

    def __init__(self, handle: str):
        self.handle = handle
        self.level = 1
        self.xp = 0
        self.credits = 500
        self.reputation = 0

        # Skills
        self.skills = {
            'hacking': 1,
            'stealth': 1,
            'forensics': 1,
            'encryption': 1
        }

        # Inventory
        self.tools = ['basic_scanner', 'port_sniffer']
        self.exploits = ['buffer_overflow']
        self.data_stolen = []
        self.equipped_tools = []

        # New systems
        self.heat = 0  # 0-100, authorities tracking
        self.stealth_mode = False
        self.total_missions = 0
        self.successful_missions = 0
        self.failed_missions = 0
        self.total_credits_earned = 0
        self.achievements = []
        self.moral_alignment = 0  # -100 (ruthless) to +100 (ethical)
        self.choices_made = []  # Track story choices

    def add_xp(self, amount: int):
        """Add experience points and check for level up"""
        self.xp += amount

        # Level up at 100 XP per level
        while self.xp >= self.level * 100:
            self.xp -= self.level * 100
            self.level += 1
            Terminal.print_box([
                f"{Colors.SUCCESS}LEVEL UP!{Colors.RESET}",
                f"You are now level {self.level}",
                "Skill points available: 1"
            ], Colors.SUCCESS)
            self.allocate_skill_point()

    def allocate_skill_point(self):
        """Allow player to allocate a skill point"""
        print(f"\n{Colors.HEADER}Choose a skill to improve:{Colors.RESET}")
        for i, (skill, level) in enumerate(self.skills.items(), 1):
            print(f"{i}. {skill.capitalize()}: {level}")

        while True:
            try:
                choice = input(f"\n{Colors.ACCENT}>{Colors.RESET} ").strip()
                if choice.isdigit() and 1 <= int(choice) <= len(self.skills):
                    skill_name = list(self.skills.keys())[int(choice) - 1]
                    self.skills[skill_name] += 1
                    print(f"{Colors.SUCCESS}+1 {skill_name.capitalize()}{Colors.RESET}")
                    break
            except:
                pass

    def add_heat(self, amount: int):
        """Add heat level (authorities tracking)"""
        self.heat = min(100, max(0, self.heat + amount))

        if self.heat >= 80:
            print(f"\n{Colors.ERROR}⚠ CRITICAL HEAT LEVEL ⚠{Colors.RESET}")
            print(f"{Colors.WARNING}Authorities closing in. Lay low!{Colors.RESET}\n")
        elif self.heat >= 50:
            print(f"\n{Colors.WARNING}⚠ HIGH HEAT - Increased surveillance{Colors.RESET}\n")

    def reduce_heat(self, amount: int):
        """Reduce heat by laying low"""
        old_heat = self.heat
        self.heat = max(0, self.heat - amount)
        if old_heat > 0:
            print(f"{Colors.SUCCESS}Heat reduced: {old_heat} → {self.heat}{Colors.RESET}")

    def check_achievement(self, achievement_id: str, name: str, description: str):
        """Check and unlock achievement"""
        if achievement_id not in self.achievements:
            self.achievements.append(achievement_id)
            Terminal.print_box([
                f"{Colors.ACCENT}🏆 ACHIEVEMENT UNLOCKED 🏆{Colors.RESET}",
                "",
                f"{name}",
                f"{Colors.DIM}{description}{Colors.RESET}"
            ], Colors.ACCENT)
            time.sleep(2)

    def get_success_rate(self) -> float:
        """Calculate mission success rate"""
        if self.total_missions == 0:
            return 0.0
        return (self.successful_missions / self.total_missions) * 100

    def display_stats(self):
        """Display player statistics"""
        heat_bar = self.get_heat_bar()
        success_rate = self.get_success_rate()
        alignment = "ETHICAL" if self.moral_alignment > 30 else "RUTHLESS" if self.moral_alignment < -30 else "NEUTRAL"

        Terminal.print_box([
            f"HANDLE: {self.handle}",
            f"LEVEL: {self.level} | XP: {self.xp}/{self.level * 100}",
            f"CREDITS: ¤{self.credits}",
            f"REPUTATION: {self.reputation}",
            "",
            f"HEAT: {heat_bar}",
            f"ALIGNMENT: {alignment} ({self.moral_alignment:+d})",
            "",
            "SKILLS:",
            f"  Hacking: {self.skills['hacking']}",
            f"  Stealth: {self.skills['stealth']}",
            f"  Forensics: {self.skills['forensics']}",
            f"  Encryption: {self.skills['encryption']}",
            "",
            "STATISTICS:",
            f"  Missions: {self.successful_missions}/{self.total_missions} ({success_rate:.1f}%)",
            f"  Credits Earned: ¤{self.total_credits_earned}",
            f"  Achievements: {len(self.achievements)}",
            "",
            f"TOOLS: {len(self.tools)} | EXPLOITS: {len(self.exploits)}"
        ], Colors.HEADER)

    def get_heat_bar(self) -> str:
        """Get visual heat level bar"""
        bars = int(self.heat / 10)
        empty = 10 - bars

        if self.heat >= 80:
            color = Colors.ERROR
        elif self.heat >= 50:
            color = Colors.WARNING
        else:
            color = Colors.SUCCESS

        return f"{color}{'█' * bars}{'░' * empty}{Colors.RESET} {self.heat}/100"


class HackingMinigame:
    """Various hacking minigames and challenges"""

    @staticmethod
    def port_scan(difficulty: int = 3) -> bool:
        """Port scanning minigame"""
        Terminal.print_header("PORT SCANNER v2.4")
        print(f"{Colors.SYSTEM}Scanning target system...{Colors.RESET}\n")

        Terminal.loading_bar(1.5, "SCANNING")

        # Generate random open ports
        all_ports = [21, 22, 23, 25, 80, 443, 3306, 5432, 8080, 27017]
        open_ports = random.sample(all_ports, difficulty + 2)

        print(f"\n{Colors.SUCCESS}OPEN PORTS DETECTED:{Colors.RESET}")
        for port in sorted(open_ports):
            service = {
                21: "FTP", 22: "SSH", 23: "TELNET", 25: "SMTP",
                80: "HTTP", 443: "HTTPS", 3306: "MySQL", 5432: "PostgreSQL",
                8080: "HTTP-ALT", 27017: "MongoDB"
            }[port]
            print(f"  {Colors.ACCENT}[{port}]{Colors.RESET} {service}")

        print(f"\n{Colors.WARNING}Select the most vulnerable port to exploit:{Colors.RESET}")

        # Determine vulnerable port (lower ports are "older" and more vulnerable)
        vulnerable_port = min(open_ports)

        try:
            user_choice = int(input(f"{Colors.ACCENT}>{Colors.RESET} ").strip())

            if user_choice == vulnerable_port:
                Terminal.type_text(f"{Colors.SUCCESS}[+] Exploit successful! Access granted.{Colors.RESET}", 0.02)
                return True
            else:
                Terminal.type_text(f"{Colors.ERROR}[!] Exploit failed. Firewall triggered.{Colors.RESET}", 0.02)
                return False
        except:
            print(f"{Colors.ERROR}Invalid input{Colors.RESET}")
            return False

    @staticmethod
    def password_crack(difficulty: int = 3) -> bool:
        """Password cracking challenge"""
        Terminal.print_header("BRUTE FORCE ATTACK")

        # Generate password pattern
        patterns = [
            ("admin123", "Common weak password"),
            ("p@ssw0rd", "Leetspeak substitution"),
            ("qwerty2024", "Keyboard pattern + year"),
            ("Tr0ub4dor&3", "XKCD password"),
            ("CorrectHorseBatteryStaple", "Random word combination")
        ]

        target_password, hint = random.choice(patterns[:difficulty + 2])

        print(f"{Colors.SYSTEM}TARGET: Corporate Administrator Account{Colors.RESET}")
        print(f"{Colors.WARNING}HINT: {hint}{Colors.RESET}\n")

        attempts = 3

        for attempt in range(attempts):
            Terminal.loading_bar(0.8, "ANALYZING HASH")

            user_guess = input(f"\n{Colors.ACCENT}Enter password guess ({attempts - attempt} attempts left):{Colors.RESET} ")

            if user_guess.lower() == target_password.lower():
                Terminal.type_text(f"\n{Colors.SUCCESS}[+] PASSWORD CRACKED: {target_password}{Colors.RESET}", 0.02)
                return True
            else:
                # Give feedback
                if len(user_guess) == len(target_password):
                    print(f"{Colors.WARNING}[!] Correct length, wrong password{Colors.RESET}")
                else:
                    print(f"{Colors.ERROR}[!] Incorrect{Colors.RESET}")

        print(f"\n{Colors.ERROR}[!] LOCKOUT TRIGGERED. Mission failed.{Colors.RESET}")
        return False

    @staticmethod
    def firewall_bypass(difficulty: int = 3) -> bool:
        """Firewall bypass puzzle"""
        Terminal.print_header("FIREWALL BYPASS")

        print(f"{Colors.SYSTEM}Analyzing firewall rules...{Colors.RESET}\n")
        Terminal.loading_bar(1.0, "ANALYZING")

        # Binary sequence puzzle
        sequence_length = 4 + difficulty
        correct_sequence = [random.randint(0, 1) for _ in range(sequence_length)]

        print(f"\n{Colors.WARNING}FIREWALL DETECTED: {sequence_length}-bit security protocol{Colors.RESET}")
        print(f"{Colors.SYSTEM}Bypass by entering the correct binary sequence{Colors.RESET}")
        print(f"{Colors.DIM}(Hint: Watch for packet patterns){Colors.RESET}\n")

        # Show scrambled hints
        for i in range(5):
            hint_seq = correct_sequence.copy()
            if i < 3:  # Scramble first 3 displays
                random.shuffle(hint_seq)

            print(f"{Colors.ACCENT}{''.join(map(str, hint_seq))}{Colors.RESET}")
            time.sleep(0.3)

        print(f"\n{Colors.SUCCESS}Last sequence was correct pattern!{Colors.RESET}")

        user_input = input(f"\n{Colors.ACCENT}Enter binary sequence:{Colors.RESET} ").strip()

        try:
            user_sequence = [int(c) for c in user_input if c in '01']

            if user_sequence == correct_sequence:
                Terminal.type_text(f"{Colors.SUCCESS}[+] Firewall bypassed!{Colors.RESET}", 0.02)
                return True
            else:
                Terminal.type_text(f"{Colors.ERROR}[!] Invalid sequence. Intrusion detected!{Colors.RESET}", 0.02)
                return False
        except:
            print(f"{Colors.ERROR}Invalid input{Colors.RESET}")
            return False

    @staticmethod
    def sql_injection(difficulty: int = 3) -> bool:
        """SQL injection challenge"""
        Terminal.print_header("SQL INJECTION EXPLOIT")

        print(f"{Colors.SYSTEM}Target: Database login portal{Colors.RESET}")
        print(f"{Colors.WARNING}Objective: Bypass authentication{Colors.RESET}\n")

        # Show vulnerable code
        print(f"{Colors.DIM}-- Vulnerable Query --")
        print(f"SELECT * FROM users WHERE username='{Colors.ACCENT}[INPUT]{Colors.DIM}'")
        print(f"  AND password='{Colors.ACCENT}[INPUT]{Colors.DIM}'{Colors.RESET}\n")

        correct_injections = [
            "' OR '1'='1",
            "admin' --",
            "' OR 1=1 --",
            "admin' #"
        ]

        attempts = 2

        for attempt in range(attempts):
            user_input = input(f"{Colors.ACCENT}Enter SQL injection payload ({attempts - attempt} attempts):{Colors.RESET} ")

            # Check if input is a valid injection
            if any(inj in user_input.lower() for inj in [x.lower() for x in correct_injections]):
                print(f"\n{Colors.SYSTEM}Executing query...{Colors.RESET}")
                Terminal.loading_bar(1.0, "INJECTING")
                Terminal.type_text(f"{Colors.SUCCESS}[+] Authentication bypassed! Database access granted.{Colors.RESET}", 0.02)
                return True
            else:
                print(f"{Colors.ERROR}[!] Query failed. {attempts - attempt - 1} attempts remaining.{Colors.RESET}")

        return False

    @staticmethod
    def packet_analysis(difficulty: int = 3) -> bool:
        """Network packet analysis minigame"""
        Terminal.print_header("PACKET SNIFFER v3.1")

        print(f"{Colors.SYSTEM}Analyzing network traffic...{Colors.RESET}\n")
        Terminal.loading_bar(1.0, "CAPTURING")

        # Generate packet traffic
        normal_packets = [
            "HTTP GET /index.html",
            "DNS QUERY google.com",
            "HTTPS POST /api/data",
            "ICMP PING 8.8.8.8",
            "SSH HANDSHAKE port:22"
        ]

        malicious_packets = [
            "SQL INJECTION ATTEMPT",
            "BUFFER OVERFLOW EXPLOIT",
            "BACKDOOR SHELL CONNECTION",
            "CREDENTIAL HARVESTING",
            "MALWARE C2 BEACON"
        ]

        # Mix packets
        all_packets = normal_packets + random.sample(malicious_packets, min(difficulty + 1, len(malicious_packets)))
        random.shuffle(all_packets)

        print(f"\n{Colors.WARNING}Identify ALL malicious packets:{Colors.RESET}\n")

        for i, packet in enumerate(all_packets, 1):
            color = Colors.ERROR if any(mal.lower() in packet.lower() for mal in malicious_packets) else Colors.DIM
            print(f"{Colors.ACCENT}{i}.{Colors.RESET} {color}{packet}{Colors.RESET}")

        print(f"\n{Colors.SYSTEM}Enter packet numbers separated by spaces (e.g., 1 3 5):{Colors.RESET}")

        try:
            user_input = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()
            selected = set(int(x) for x in user_input.split())

            # Determine correct answers
            correct = set()
            for i, packet in enumerate(all_packets, 1):
                if any(mal in packet for mal in malicious_packets):
                    correct.add(i)

            if selected == correct:
                Terminal.type_text(f"{Colors.SUCCESS}[+] All threats identified! Network secured.{Colors.RESET}", 0.02)
                return True
            else:
                missed = correct - selected
                false_pos = selected - correct
                if missed:
                    print(f"{Colors.ERROR}[!] Missed threats: {missed}{Colors.RESET}")
                if false_pos:
                    print(f"{Colors.WARNING}[!] False positives: {false_pos}{Colors.RESET}")
                return False
        except:
            print(f"{Colors.ERROR}Invalid input{Colors.RESET}")
            return False

    @staticmethod
    def crypto_decode(difficulty: int = 3) -> bool:
        """Cryptography decoding challenge"""
        Terminal.print_header("CRYPTO ANALYZER")

        ciphers = [
            ("SGVsbG8gV29ybGQ=", "Base64", "Hello World"),
            ("Uryyb Jbeyq", "ROT13", "Hello World"),
            ("01001000 01101001", "Binary", "Hi"),
            ("48656c6c6f", "Hex", "Hello")
        ]

        encoded, cipher_type, decoded = random.choice(ciphers[:difficulty + 1])

        print(f"{Colors.SYSTEM}Encrypted message intercepted:{Colors.RESET}")
        print(f"\n{Colors.WARNING}{encoded}{Colors.RESET}\n")
        print(f"{Colors.DIM}Hint: Encoding type: {cipher_type}{Colors.RESET}\n")

        attempts = 2

        for attempt in range(attempts):
            user_guess = input(f"{Colors.ACCENT}Enter decoded message ({attempts - attempt} attempts):{Colors.RESET} ").strip()

            if user_guess.lower() == decoded.lower():
                Terminal.type_text(f"{Colors.SUCCESS}[+] Message decrypted: {decoded}{Colors.RESET}", 0.02)
                return True
            else:
                print(f"{Colors.ERROR}[!] Incorrect decryption{Colors.RESET}")

        print(f"{Colors.WARNING}[!] Correct answer was: {decoded}{Colors.RESET}")
        return False

    @staticmethod
    def memory_exploit(difficulty: int = 3) -> bool:
        """Memory buffer overflow simulation"""
        Terminal.print_header("BUFFER OVERFLOW EXPLOIT")

        print(f"{Colors.SYSTEM}Target: Legacy C application{Colors.RESET}")
        print(f"{Colors.WARNING}Objective: Overwrite return pointer{Colors.RESET}\n")

        buffer_size = 8
        target_address = "0xDEADBEEF"

        print(f"{Colors.DIM}Buffer size: {buffer_size} bytes{Colors.RESET}")
        print(f"{Colors.DIM}Target address: {target_address}{Colors.RESET}\n")

        # Show vulnerable code
        print(f"{Colors.SYSTEM}Vulnerable code:{Colors.RESET}")
        print(f"{Colors.DIM}void login(char *input) {{\n  char buffer[8];\n  strcpy(buffer, input);\n}}{Colors.RESET}\n")

        print(f"{Colors.WARNING}Craft payload to overflow buffer and inject {target_address}:{Colors.RESET}")

        payload_length = buffer_size + 4 + len(target_address)

        user_input = input(f"{Colors.ACCENT}Enter payload (or 'auto' for automatic):{Colors.RESET} ").strip()

        if user_input.lower() == 'auto' or len(user_input) >= payload_length:
            Terminal.loading_bar(1.0, "EXPLOITING")
            Terminal.type_text(f"{Colors.SUCCESS}[+] Buffer overflowed! Shell access gained.{Colors.RESET}", 0.02)
            return True
        else:
            print(f"{Colors.ERROR}[!] Payload too short. Buffer not overflowed.{Colors.RESET}")
            return False

    @staticmethod
    def social_engineering(difficulty: int = 3) -> bool:
        """Social engineering challenge"""
        Terminal.print_header("SOCIAL ENGINEERING")

        scenarios = [
            {
                'context': "You're calling a company help desk pretending to be an employee.",
                'question': "What's the best approach?",
                'options': [
                    "Demand immediate password reset",
                    "Build rapport, mention recent company events, gradually request access",
                    "Threaten legal action if they don't comply",
                    "Pretend to be the CEO"
                ],
                'correct': 1
            },
            {
                'context': "You need to get physical access to a secure building.",
                'question': "What's your strategy?",
                'options': [
                    "Tailgate behind someone while carrying coffee and papers",
                    "Break a window",
                    "Bribe the security guard",
                    "Call in a fake bomb threat"
                ],
                'correct': 0
            },
            {
                'context': "You're crafting a phishing email to a CFO.",
                'question': "What's most effective?",
                'options': [
                    "Generic 'Your account is locked' message",
                    "Urgent request from 'CEO' about wire transfer",
                    "Nigerian prince scam",
                    "Random malware attachment"
                ],
                'correct': 1
            }
        ]

        scenario = random.choice(scenarios)

        print(f"{Colors.SYSTEM}Scenario:{Colors.RESET}")
        print(f"{Colors.WARNING}{scenario['context']}{Colors.RESET}\n")
        print(f"{Colors.HEADER}{scenario['question']}{Colors.RESET}\n")

        for i, option in enumerate(scenario['options']):
            print(f"{Colors.ACCENT}{i + 1}.{Colors.RESET} {option}")

        try:
            choice = int(input(f"\n{Colors.ACCENT}Your choice:{Colors.RESET} ").strip()) - 1

            if choice == scenario['correct']:
                Terminal.type_text(f"{Colors.SUCCESS}[+] Target manipulated successfully!{Colors.RESET}", 0.02)
                return True
            else:
                Terminal.type_text(f"{Colors.ERROR}[!] Target became suspicious. Access denied.{Colors.RESET}", 0.02)
                return False
        except:
            print(f"{Colors.ERROR}Invalid input{Colors.RESET}")
            return False


class Mission:
    """Mission structure"""

    def __init__(self, id: str, title: str, description: str, difficulty: int,
                 reward: int, xp: int, required_level: int = 1):
        self.id = id
        self.title = title
        self.description = description
        self.difficulty = difficulty
        self.reward = reward
        self.xp = xp
        self.required_level = required_level
        self.completed = False

    def display(self):
        """Display mission details"""
        difficulty_str = "█" * self.difficulty + "░" * (5 - self.difficulty)

        Terminal.print_box([
            f"MISSION: {self.title}",
            f"",
            self.description,
            f"",
            f"DIFFICULTY: {difficulty_str}",
            f"REWARD: ¤{self.reward}",
            f"XP: +{self.xp}",
            f"REQUIRED LEVEL: {self.required_level}"
        ], Colors.ACCENT)


class Game:
    """Main game controller"""

    def __init__(self):
        self.player: Optional[Player] = None
        self.audio = AudioPlayer()
        self.missions: List[Mission] = []
        self.current_mission: Optional[Mission] = None
        self.running = True
        self.difficulty = "Normal"  # Easy, Normal, Hard, Expert
        self.emails = []
        self.news_feed = []
        self.rival_hackers = []
        self.init_rivals()
        self.init_missions()
        self.init_emails()

    def init_rivals(self):
        """Initialize rival hackers"""
        self.rival_hackers = [
            {
                'name': 'PhantomByte',
                'level': random.randint(3, 7),
                'reputation': random.randint(50, 150),
                'specialty': 'Speed',
                'active_bounties': random.randint(1, 3)
            },
            {
                'name': 'NeonGhost',
                'level': random.randint(4, 8),
                'reputation': random.randint(60, 180),
                'specialty': 'Stealth',
                'active_bounties': random.randint(1, 3)
            },
            {
                'name': 'CipherQueen',
                'level': random.randint(5, 10),
                'reputation': random.randint(80, 200),
                'specialty': 'Encryption',
                'active_bounties': random.randint(1, 4)
            },
            {
                'name': 'V0rtex',
                'level': random.randint(2, 6),
                'reputation': random.randint(40, 120),
                'specialty': 'Social Engineering',
                'active_bounties': random.randint(1, 2)
            }
        ]

    def init_emails(self):
        """Initialize starting emails"""
        self.emails = [
            {
                'from': 'The Architect',
                'subject': 'Welcome to HOME/DARKSEC',
                'body': 'You\'ve taken your first steps into a darker world. Check your missions and prove yourself.',
                'read': False,
                'timestamp': 'Day 1'
            }
        ]

    def init_missions(self):
        """Initialize all game missions"""
        self.missions = [
            # Beginner Tier
            Mission(
                "m01",
                "First Blood",
                "Break into a small corporate server. Basic security.\nLearn the fundamentals of network infiltration.",
                1, 500, 100, 1
            ),
            Mission(
                "m02",
                "Coffee Shop Wifi",
                "Intercept traffic from a local coffee shop network.\nSniff credentials from unsecured connections.",
                1, 600, 120, 1
            ),
            Mission(
                "m03",
                "Email Phishing",
                "Launch a phishing campaign against a small business.\nCraft convincing fake emails to steal credentials.",
                2, 800, 150, 2
            ),
            # Intermediate Tier
            Mission(
                "m04",
                "Data Heist",
                "Steal confidential files from a tech startup.\nFirewall protection enabled. Stealth required.",
                2, 1200, 250, 2
            ),
            Mission(
                "m05",
                "Ransomware Deploy",
                "Deploy ransomware to a mid-size company network.\nEncrypt their systems and demand payment.",
                3, 2000, 350, 3
            ),
            Mission(
                "m06",
                "Bank Job",
                "Infiltrate banking systems and transfer funds.\nAdvanced security measures in place.",
                3, 3000, 500, 3
            ),
            Mission(
                "m07",
                "Crypto Exchange Hack",
                "Breach a cryptocurrency exchange's hot wallet.\nSteal millions in digital assets.",
                3, 4000, 600, 4
            ),
            # Advanced Tier
            Mission(
                "m08",
                "Corporate Espionage",
                "Extract R&D data from a megacorp competitor.\nMilitary-grade encryption detected.",
                4, 6000, 900, 5
            ),
            Mission(
                "m09",
                "Social Media Blackout",
                "Take down a major social media platform.\nDDoS attack on global infrastructure.",
                4, 7500, 1100, 6
            ),
            Mission(
                "m10",
                "Hospital Hijack",
                "Infiltrate hospital systems to expose corruption.\nCritical infrastructure - avoid casualties.",
                4, 8000, 1200, 6
            ),
            # Expert Tier
            Mission(
                "m11",
                "Military Contractor",
                "Hack defense contractor for weapon blueprints.\nNSA-level security systems active.",
                5, 12000, 1800, 8
            ),
            Mission(
                "m12",
                "Ghost Protocol",
                "Take down government surveillance system.\nMaximum security. Disable the watchers.",
                5, 15000, 2200, 9
            ),
            Mission(
                "m13",
                "The Architect's Test",
                "Final challenge from The Architect himself.\nProve you're worthy of joining the inner circle.",
                5, 20000, 3000, 10
            ),
            # NEW MISSIONS - Expansion Pack
            Mission(
                "m14",
                "IoT Botnet",
                "Build a botnet from compromised IoT devices.\nSmart homes, cameras, thermostats - all vulnerable.",
                2, 1500, 300, 2
            ),
            Mission(
                "m15",
                "Stock Market Manipulation",
                "Insider trading through hacked brokerage accounts.\nTime the market with stolen information.",
                3, 5000, 700, 4
            ),
            Mission(
                "m16",
                "Election Interference",
                "Breach voting machine databases.\nDemocracy hangs in the balance.",
                4, 8500, 1300, 6
            ),
            Mission(
                "m17",
                "Zero-Day Auction",
                "Discover and sell a critical zero-day exploit.\nDark web bidding war expected.",
                3, 4500, 650, 4
            ),
            Mission(
                "m18",
                "Identity Theft Ring",
                "Steal thousands of identities from credit bureaus.\nSell on dark web marketplaces.",
                3, 3500, 550, 3
            ),
            Mission(
                "m19",
                "Smart City Takeover",
                "Hack city infrastructure systems.\nTraffic lights, power grid, water supply under your control.",
                5, 16000, 2500, 9
            ),
            Mission(
                "m20",
                "Satellite Hijack",
                "Take control of a communications satellite.\nGlobal reach, unlimited power.",
                5, 18000, 2800, 10
            ),
            Mission(
                "m21",
                "AI Research Theft",
                "Steal cutting-edge AI models from tech giants.\nThe future of technology in your hands.",
                4, 9000, 1400, 7
            ),
            Mission(
                "m22",
                "Nuclear Facility",
                "Breach nuclear plant security systems.\nUltimate power, ultimate risk.",
                5, 25000, 3500, 11
            ),
            Mission(
                "m23",
                "The Final Breach",
                "Hack the unhackable - the most secure system ever built.\nLegend status awaits.",
                5, 30000, 4000, 12
            )
        ]

    def show_intro(self):
        """Display game intro sequence with animations"""
        Terminal.clear()
        self.audio.play('menu', loop=True)  # Loop menu music

        # Animated binary rain effect
        print(f"{Colors.SUCCESS}{Colors.DIM}")
        for _ in range(8):
            try:
                print(get_random_binary_line())
            except:
                print(''.join(random.choice(['0', '1']) for _ in range(60)))
            time.sleep(0.05)
        print(Colors.RESET)

        # ASCII art logo from library
        try:
            print(f"{Colors.ACCENT}{Colors.BRIGHT}{LOGO_MAIN}{Colors.RESET}")
        except:
            # Fallback logo
            print(f"{Colors.ACCENT}{Colors.BRIGHT}HOME/DARKSEC{Colors.RESET}")

        time.sleep(0.5)
        self.audio.show_visualizer(1.5)

        # Animated connection sequence with sounds
        self.audio.play_sound('beep_low')
        Terminal.type_text(f"\n{Colors.SYSTEM}[*] Initializing secure shell...{Colors.RESET}", 0.02)
        time.sleep(0.3)
        self.audio.play_sound('beep_low')
        Terminal.type_text(f"{Colors.SYSTEM}[*] Connecting to darknet nodes...{Colors.RESET}", 0.02)
        time.sleep(0.3)
        self.audio.play_sound('beep_low')
        Terminal.type_text(f"{Colors.SYSTEM}[*] Bypassing firewalls...{Colors.RESET}", 0.02)
        Terminal.loading_bar(1.0, "CONNECTING")

        self.audio.play_sound('beep_high')
        Terminal.type_text(f"\n{Colors.SUCCESS}[✓] ACCESS GRANTED{Colors.RESET}", 0.02)
        Terminal.type_text(f"\n{Colors.WARNING}Welcome to the digital underground.{Colors.RESET}\n", 0.02)

        time.sleep(1)

    def create_character(self):
        """Character creation or load existing"""
        Terminal.print_header("IDENTITY CREATION")

        Terminal.type_text(f"{Colors.SYSTEM}In the digital underground, you need a handle.{Colors.RESET}\n", 0.03)
        Terminal.type_text(f"{Colors.SYSTEM}Choose wisely. Reputation is everything.{Colors.RESET}\n", 0.03)

        while True:
            handle = input(f"\n{Colors.ACCENT}Enter your hacker handle:{Colors.RESET} ").strip()

            if handle and len(handle) >= 3:
                # Check if save exists
                save_file = f".darksec_save_{handle.lower()}.json"

                if os.path.exists(save_file):
                    print(f"\n{Colors.WARNING}Existing identity found.{Colors.RESET}")
                    print(f"{Colors.ACCENT}1.{Colors.RESET} Load existing progress")
                    print(f"{Colors.ACCENT}2.{Colors.RESET} Start new game (will overwrite)")
                    print(f"{Colors.ACCENT}3.{Colors.RESET} Choose different handle\n")

                    choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

                    if choice == '1':
                        if self.load_game(handle):
                            Terminal.clear()
                            return
                        else:
                            continue
                    elif choice == '2':
                        # Delete old save
                        try:
                            os.remove(save_file)
                        except:
                            pass
                        self.player = Player(handle)
                    elif choice == '3':
                        continue
                    else:
                        continue
                else:
                    self.player = Player(handle)

                Terminal.type_text(f"\n{Colors.SUCCESS}Identity created: {handle}{Colors.RESET}", 0.02)
                Terminal.type_text(f"{Colors.SYSTEM}Uploading consciousness to the network...{Colors.RESET}\n", 0.02)
                Terminal.loading_bar(2.0, "UPLOADING")

                break
            else:
                print(f"{Colors.ERROR}Handle must be at least 3 characters{Colors.RESET}")

        time.sleep(0.5)
        Terminal.clear()
        self.show_story_intro()

    def show_story_intro(self):
        """Display story introduction"""
        Terminal.print_header("INCOMING MESSAGE")

        story = f"""{Colors.SYSTEM}
From: {Colors.ACCENT}[UNKNOWN]{Colors.SYSTEM}
Subject: {Colors.WARNING}Opportunity{Colors.SYSTEM}

{Colors.RESET}
Welcome to the shadows, {Colors.ACCENT}{self.player.handle}{Colors.RESET}.

I've been watching you. Your skills haven't gone unnoticed.

The mega-corporations run this world. They control everything:
governments, media, your data, your life. But they're not
untouchable.

I represent a group that fights back. We expose their secrets,
redistribute their wealth, bring justice to the powerless.

We need someone like you.

Complete missions. Prove yourself. Climb the ranks.

The darkness is deep, but there's light at the end... if you
can survive.

Your first mission awaits.

{Colors.SYSTEM}- The Architect{Colors.RESET}
"""

        for line in story.split('\n'):
            print(line)
            time.sleep(0.15)

        input(f"\n{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
        Terminal.clear()

    def main_menu(self):
        """Main menu loop"""
        while self.running:
            self.audio.play('menu')

            # Show status bar
            self.show_status_bar()

            Terminal.print_header(f"HOME/DARKSEC TERMINAL - {self.player.handle}")

            # Show unread email indicator
            unread = sum(1 for e in self.emails if not e['read'])
            email_indicator = f" {Colors.WARNING}({unread} new){Colors.RESET}" if unread > 0 else ""

            print(f"{Colors.ACCENT}1.{Colors.RESET} View Missions")
            print(f"{Colors.ACCENT}2.{Colors.RESET} Character Stats")
            print(f"{Colors.ACCENT}3.{Colors.RESET} Black Market")
            print(f"{Colors.ACCENT}4.{Colors.RESET} Email Inbox{email_indicator}")
            print(f"{Colors.ACCENT}5.{Colors.RESET} News Feed")
            print(f"{Colors.ACCENT}6.{Colors.RESET} Dark Web Forum")
            print(f"{Colors.ACCENT}7.{Colors.RESET} Rival Hackers")
            print(f"{Colors.ACCENT}8.{Colors.RESET} Lay Low (Reduce Heat)")
            print(f"{Colors.ACCENT}9.{Colors.RESET} Settings")
            print(f"{Colors.ACCENT}0.{Colors.RESET} Disconnect\n")

            choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

            if choice == '1':
                self.audio.play_sound('beep')
                self.mission_menu()
            elif choice == '2':
                self.audio.play_sound('beep')
                Terminal.clear()
                self.player.display_stats()
                input(f"\n{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
                Terminal.clear()
            elif choice == '3':
                self.audio.play_sound('beep')
                self.black_market()
            elif choice == '4':
                self.audio.play_sound('beep')
                self.show_emails()
            elif choice == '5':
                self.audio.play_sound('beep')
                self.show_news_feed()
            elif choice == '6':
                self.audio.play_sound('beep')
                self.dark_web_forum()
            elif choice == '7':
                self.audio.play_sound('beep')
                self.show_rivals()
            elif choice == '8':
                self.audio.play_sound('beep')
                self.lay_low()
            elif choice == '9':
                self.audio.play_sound('beep')
                self.settings_menu()
            elif choice == '0':
                self.audio.play_sound('beep_low')
                self.quit_game()
            else:
                Terminal.clear()

    def mission_menu(self):
        """Mission selection menu"""
        Terminal.clear()
        Terminal.print_header("AVAILABLE MISSIONS")

        available_missions = [m for m in self.missions if not m.completed
                             and m.required_level <= self.player.level]

        if not available_missions:
            print(f"{Colors.WARNING}No missions available at your level.{Colors.RESET}")
            print(f"{Colors.SYSTEM}Complete more missions to unlock new opportunities.{Colors.RESET}\n")
            input(f"{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
            Terminal.clear()
            return

        for i, mission in enumerate(available_missions, 1):
            status = f"{Colors.SUCCESS}[AVAILABLE]{Colors.RESET}" if not mission.completed else f"{Colors.DIM}[COMPLETED]{Colors.RESET}"
            print(f"{Colors.ACCENT}{i}.{Colors.RESET} {mission.title} {status}")

        print(f"{Colors.ACCENT}0.{Colors.RESET} Back\n")

        choice = input(f"{Colors.ACCENT}Select mission:{Colors.RESET} ").strip()

        try:
            choice_num = int(choice)
            if choice_num == 0:
                Terminal.clear()
                return
            elif 1 <= choice_num <= len(available_missions):
                Terminal.clear()
                self.start_mission(available_missions[choice_num - 1])
            else:
                Terminal.clear()
        except:
            Terminal.clear()

    def start_mission(self, mission: Mission):
        """Start a mission"""
        self.current_mission = mission
        self.audio.play('mission')
        self.audio.play_sound('alert')

        mission.display()

        print(f"\n{Colors.WARNING}Accept this mission?{Colors.RESET}")
        print(f"{Colors.ACCENT}1.{Colors.RESET} Accept")
        print(f"{Colors.ACCENT}2.{Colors.RESET} Decline\n")

        choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

        if choice == '1':
            self.audio.play_sound('beep_high')
            Terminal.clear()
            self.execute_mission(mission)
        else:
            self.audio.play_sound('beep_low')
            Terminal.clear()

    def execute_mission(self, mission: Mission):
        """Execute mission sequence"""
        self.audio.play('hacking')

        Terminal.print_header(f"MISSION: {mission.title}")

        Terminal.type_text(f"{Colors.SYSTEM}Establishing connection to target...{Colors.RESET}", 0.02)
        Terminal.loading_bar(1.5, "CONNECTING")
        Terminal.type_text(f"{Colors.SUCCESS}Connection established.{Colors.RESET}\n", 0.02)

        time.sleep(0.5)

        # Show visualizer during mission
        self.audio.show_visualizer(1.0)

        # Mission consists of multiple hacking challenges
        all_challenges = [
            ('Port Scan', HackingMinigame.port_scan),
            ('Firewall Bypass', HackingMinigame.firewall_bypass),
            ('SQL Injection', HackingMinigame.sql_injection),
            ('Password Crack', HackingMinigame.password_crack),
            ('Packet Analysis', HackingMinigame.packet_analysis),
            ('Crypto Decode', HackingMinigame.crypto_decode),
            ('Memory Exploit', HackingMinigame.memory_exploit),
            ('Social Engineering', HackingMinigame.social_engineering)
        ]

        # Select challenges based on difficulty
        num_challenges = 2 + mission.difficulty
        challenges = random.sample(all_challenges, min(num_challenges, len(all_challenges)))

        # Execute challenges
        for i, (challenge_name, challenge_func) in enumerate(challenges, 1):
            Terminal.type_text(f"\n{Colors.HEADER}[PHASE {i}/{len(challenges)}] {challenge_name}{Colors.RESET}\n", 0.02)
            time.sleep(0.5)

            success = challenge_func(mission.difficulty)

            if not success:
                self.audio.play_sound('glitch')
                time.sleep(0.3)
                self.mission_failed()
                return

            # Show victory visualizer after each phase
            self.audio.play_sound('beep_high')
            self.audio.show_visualizer(0.8)
            time.sleep(1)

        # Mission success
        self.mission_success(mission)

    def mission_success(self, mission: Mission):
        """Handle successful mission completion"""
        Terminal.clear()
        self.audio.play('success')
        self.audio.play_sound('success')

        Terminal.matrix_effect(15, 0.8)
        self.audio.show_visualizer(2.0)

        Terminal.print_box([
            f"{Colors.SUCCESS}MISSION COMPLETE{Colors.RESET}",
            "",
            f"{mission.title}",
            "",
            f"+¤{mission.reward}",
            f"+{mission.xp} XP",
            f"+10 Reputation"
        ], Colors.SUCCESS)

        # Award rewards
        self.player.credits += mission.reward
        self.player.total_credits_earned += mission.reward
        self.player.reputation += 10
        self.player.add_xp(mission.xp)
        mission.completed = True

        # Update stats
        self.player.total_missions += 1
        self.player.successful_missions += 1

        # Add heat based on mission difficulty
        heat_gain = mission.difficulty * 5
        self.player.add_heat(heat_gain)

        # Check achievements
        if self.player.successful_missions == 1:
            self.player.check_achievement("first_blood", "First Blood", "Complete your first mission")

        if self.player.total_credits_earned >= 10000:
            self.player.check_achievement("millionaire", "Millionaire", "Earn ¤10,000 total")

        if self.player.level >= 10:
            self.player.check_achievement("level_10", "Elite Hacker", "Reach level 10")

        if self.player.reputation >= 100:
            self.player.check_achievement("notorious", "Notorious", "Reach 100 reputation")

        if all(m.completed for m in self.missions):
            self.player.check_achievement("completionist", "Completionist", "Complete all missions")

        # Add news article
        news_headlines = [
            (f"Data Breach at Major Corporation", f"Security experts report massive data leak affecting millions. Analysts suspect skilled hacker involvement. Authorities investigating."),
            (f"Cybersecurity Firms on High Alert", f"Following recent attacks, private security companies increase vigilance. One anonymous source claims 'This hacker is different - highly skilled and methodical.'"),
            (f"Financial Systems Compromised", f"Multiple banks report unauthorized access attempts. While no funds were stolen, security protocols have been breached. Identity of perpetrator remains unknown."),
            (f"Corporate Whistleblower or Criminal?", f"Debate rages online about recent hacks. Some see the perpetrator as a digital Robin Hood, others as a dangerous criminal threatening infrastructure."),
            (f"Government Agencies Increase Cyber Patrols", f"In response to growing threats, federal agencies dedicate more resources to tracking elite hackers. 'We will find them,' promises task force leader.")
        ]

        headline, content = random.choice(news_headlines)
        self.add_news(headline, content)

        # Send congratulations email
        self.emails.append({
            'from': 'The Architect',
            'subject': f'RE: {mission.title}',
            'body': f"Excellent work on {mission.title}. Your skills continue to impress. More opportunities await.",
            'read': False,
            'timestamp': f'Day {self.player.total_missions}'
        })

        # Check for game completion
        if all(m.completed for m in self.missions):
            self.show_ending()
            return

        input(f"\n{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
        Terminal.clear()

    def mission_failed(self):
        """Handle mission failure"""
        Terminal.clear()
        self.audio.play('danger')
        self.audio.play_sound('error')

        Terminal.type_text(f"\n{Colors.ERROR}{'█' * 60}{Colors.RESET}", 0.01)
        Terminal.print_box([
            f"{Colors.ERROR}MISSION FAILED{Colors.RESET}",
            "",
            "Connection terminated.",
            "Traces detected. Location compromised.",
            "",
            "Reputation: -5",
            "Heat: +20"
        ], Colors.ERROR)

        self.player.reputation -= 5
        self.player.total_missions += 1
        self.player.failed_missions += 1
        self.player.add_heat(20)  # Failed missions add more heat

        input(f"\n{Colors.ACCENT}Press ENTER to continue...{Colors.RESET}")
        Terminal.clear()

    def black_market(self):
        """Black market shop"""
        Terminal.clear()
        Terminal.print_header("BLACK MARKET")

        items = [
            ("Advanced Scanner", 1000, "Reveals hidden vulnerabilities"),
            ("Exploit Kit", 2000, "Collection of zero-day exploits"),
            ("Stealth Module", 1500, "Reduces detection chance"),
            ("Encryption Breaker", 2500, "Cracks advanced encryption")
        ]

        print(f"{Colors.SYSTEM}Credits: ¤{self.player.credits}{Colors.RESET}\n")

        for i, (name, price, desc) in enumerate(items, 1):
            print(f"{Colors.ACCENT}{i}.{Colors.RESET} {name} - ¤{price}")
            print(f"   {Colors.DIM}{desc}{Colors.RESET}\n")

        print(f"{Colors.ACCENT}0.{Colors.RESET} Back\n")

        choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

        try:
            choice_num = int(choice)
            if choice_num == 0:
                Terminal.clear()
                return
            elif 1 <= choice_num <= len(items):
                item_name, price, _ = items[choice_num - 1]

                if self.player.credits >= price:
                    self.player.credits -= price
                    self.player.tools.append(item_name.lower().replace(' ', '_'))
                    self.audio.play_sound('success')
                    print(f"\n{Colors.SUCCESS}Purchased: {item_name}{Colors.RESET}")
                    time.sleep(1)
                else:
                    self.audio.play_sound('error')
                    print(f"\n{Colors.ERROR}Insufficient credits{Colors.RESET}")
                    time.sleep(1)
        except:
            pass

        Terminal.clear()

    def save_game(self):
        """Save game progress"""
        Terminal.clear()
        Terminal.print_header("SAVE GAME")

        save_data = {
            'player': {
                'handle': self.player.handle,
                'level': self.player.level,
                'xp': self.player.xp,
                'credits': self.player.credits,
                'reputation': self.player.reputation,
                'skills': self.player.skills,
                'tools': self.player.tools,
                'exploits': self.player.exploits,
                'data_stolen': self.player.data_stolen,
                'heat': self.player.heat,
                'total_missions': self.player.total_missions,
                'successful_missions': self.player.successful_missions,
                'failed_missions': self.player.failed_missions,
                'total_credits_earned': self.player.total_credits_earned,
                'achievements': self.player.achievements,
                'moral_alignment': self.player.moral_alignment,
                'choices_made': self.player.choices_made
            },
            'missions': [{'id': m.id, 'completed': m.completed} for m in self.missions],
            'difficulty': self.difficulty,
            'emails': self.emails,
            'news_feed': self.news_feed
        }

        save_file = f".darksec_save_{self.player.handle.lower()}.json"

        try:
            with open(save_file, 'w') as f:
                json.dump(save_data, f, indent=2)

            Terminal.loading_bar(1.0, "SAVING")
            Terminal.type_text(f"\n{Colors.SUCCESS}Game saved successfully!{Colors.RESET}", 0.02)
            Terminal.type_text(f"\n{Colors.DIM}Save file: {save_file}{Colors.RESET}\n", 0.02)
        except Exception as e:
            Terminal.type_text(f"\n{Colors.ERROR}Save failed: {e}{Colors.RESET}\n", 0.02)

        time.sleep(2)
        Terminal.clear()

    def load_game(self, handle: str) -> bool:
        """Load game progress"""
        save_file = f".darksec_save_{handle.lower()}.json"

        if not os.path.exists(save_file):
            return False

        try:
            with open(save_file, 'r') as f:
                save_data = json.load(f)

            # Restore player data
            player_data = save_data['player']
            self.player = Player(player_data['handle'])
            self.player.level = player_data['level']
            self.player.xp = player_data['xp']
            self.player.credits = player_data['credits']
            self.player.reputation = player_data['reputation']
            self.player.skills = player_data['skills']
            self.player.tools = player_data['tools']
            self.player.exploits = player_data['exploits']
            self.player.data_stolen = player_data['data_stolen']
            self.player.heat = player_data.get('heat', 0)
            self.player.total_missions = player_data.get('total_missions', 0)
            self.player.successful_missions = player_data.get('successful_missions', 0)
            self.player.failed_missions = player_data.get('failed_missions', 0)
            self.player.total_credits_earned = player_data.get('total_credits_earned', 0)
            self.player.achievements = player_data.get('achievements', [])
            self.player.moral_alignment = player_data.get('moral_alignment', 0)
            self.player.choices_made = player_data.get('choices_made', [])

            # Restore mission progress
            mission_status = {m['id']: m['completed'] for m in save_data['missions']}
            for mission in self.missions:
                if mission.id in mission_status:
                    mission.completed = mission_status[mission.id]

            # Restore game state
            self.difficulty = save_data.get('difficulty', 'Normal')
            self.emails = save_data.get('emails', [])
            self.news_feed = save_data.get('news_feed', [])

            Terminal.loading_bar(1.5, "LOADING")
            Terminal.type_text(f"\n{Colors.SUCCESS}Game loaded successfully!{Colors.RESET}\n", 0.02)
            time.sleep(1)

            return True
        except Exception as e:
            Terminal.type_text(f"\n{Colors.ERROR}Load failed: {e}{Colors.RESET}\n", 0.02)
            time.sleep(2)
            return False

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
                self.show_emails()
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

        for i, news in enumerate(self.news_feed[:10], 1):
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
                self.show_news_feed()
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

        for rival in self.rival_hackers:
            rival['reputation'] += random.randint(-5, 15)
            rival['reputation'] = max(0, rival['reputation'])

        all_hackers = self.rival_hackers + [{
            'name': f"{self.player.handle} (YOU)",
            'level': self.player.level,
            'reputation': self.player.reputation,
            'specialty': 'All-Around',
            'active_bounties': sum(1 for m in self.missions if m.completed)
        }]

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
                self.audio.play_sound('success')
                print(f"\n{Colors.SUCCESS}Used {method}. -¤{cost}{Colors.RESET}")
                time.sleep(2)
            else:
                self.audio.play_sound('error')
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

    def show_ending(self):
        """Display game ending"""
        Terminal.clear()
        self.audio.play('success')

        ending = f"""
{Colors.ACCENT}{Colors.BRIGHT}
╔══════════════════════════════════════════════════════════════╗
║                    MISSION COMPLETE                          ║
╚══════════════════════════════════════════════════════════════╝
{Colors.RESET}

{Colors.SYSTEM}From: {Colors.ACCENT}The Architect{Colors.SYSTEM}

{Colors.RESET}
Impressive work, {Colors.ACCENT}{self.player.handle}{Colors.RESET}.

You've done what few can. The corporations are weakened,
their secrets exposed. The balance of power shifts.

But this is just the beginning. The network runs deep.
New threats emerge daily. The fight continues.

You've earned your place among us.

{Colors.SUCCESS}Welcome to the Nexus.{Colors.RESET}

{Colors.SYSTEM}
FINAL STATS:
Level: {self.player.level}
Reputation: {self.player.reputation}
Credits: ¤{self.player.credits}

Thank you for playing HOME/DARKSEC.
{Colors.RESET}
"""

        for line in ending.split('\n'):
            print(line)
            time.sleep(0.2)

        input(f"\n{Colors.ACCENT}Press ENTER to exit...{Colors.RESET}")
        self.running = False

    def quit_game(self):
        """Quit game with confirmation"""
        Terminal.clear()
        Terminal.type_text(f"{Colors.WARNING}Disconnect from the network?{Colors.RESET}\n", 0.02)

        print(f"{Colors.ACCENT}1.{Colors.RESET} Yes")
        print(f"{Colors.ACCENT}2.{Colors.RESET} No\n")

        choice = input(f"{Colors.ACCENT}>{Colors.RESET} ").strip()

        if choice == '1':
            Terminal.type_text(f"\n{Colors.SYSTEM}Closing connection...{Colors.RESET}", 0.02)
            Terminal.loading_bar(1.0, "DISCONNECTING")
            Terminal.type_text(f"{Colors.SUCCESS}Connection closed. Stay safe out there.{Colors.RESET}\n", 0.02)
            self.audio.stop()
            self.running = False
        else:
            Terminal.clear()

    def run(self):
        """Main game loop"""
        try:
            self.show_intro()
            self.create_character()
            self.main_menu()
        except KeyboardInterrupt:
            print(f"\n\n{Colors.ERROR}[!] Emergency disconnect{Colors.RESET}")
            self.audio.stop()
        except Exception as e:
            print(f"\n{Colors.ERROR}[!] System error: {e}{Colors.RESET}")
            self.audio.stop()


def main():
    """Entry point"""
    # Check for colorama and suggest installation
    if not HAS_COLOR:
        print("Note: For enhanced visuals, install colorama:")
        print("  pip install colorama\n")
        time.sleep(2)

    game = Game()
    game.run()


if __name__ == "__main__":
    main()
