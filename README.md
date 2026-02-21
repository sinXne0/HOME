<img width="1280" height="640" alt="banner" src="https://github.com/user-attachments/assets/fb3608f7-1c8c-44dc-b47a-248a3283cb28" />


<img width="1916" height="1035" alt="Screenshot From 2025-10-10 10-19-57" src="https://github.com/user-attachments/assets/82adcb53-44f9-42b1-88da-e2a3dd58328d" />

<img width="1916" height="1035" alt="Screenshot From 2025-10-10 10-19-35" src="https://github.com/user-attachments/assets/1d5f9963-0620-4334-bc45-b205d82b98a2" />

<img width="1916" height="1035" alt="Screenshot From 2025-10-10 10-19-15" src="https://github.com/user-attachments/assets/37826272-12cf-40bf-bd53-2d43414034d9" />

<img width="1916" height="1035" alt="Screenshot From 2025-10-10 10-19-05" src="https://github.com/user-attachments/assets/6bfb73c4-f083-4140-82a0-a64f4aaa8738" />







**A cyberpunk terminal-based hacking adventure with dark tech aesthetics**


---

## 🎮 Overview

**HOME/DARKSEC** is an immersive terminal-based hacking game where you play as a skilled hacker navigating the digital underground. Complete missions, crack passwords, bypass firewalls, exploit vulnerabilities, and build your reputation in the darknet.

Perfect for cybersecurity enthusiasts, retro gamers, and anyone who loves a good terminal adventure!

---

## ✨ Features

- **🖥️ Rich Terminal Interface** - Cyberpunk-styled UI with color-coded elements and ASCII art
- **🎯 Multiple Hacking Minigames** - Port scanning, password cracking, SQL injection, firewall bypass
- **📈 Progressive Difficulty** - 5 missions ranging from beginner to expert level
- **⚡ RPG Elements** - Level up, improve skills, earn credits, buy tools
- **🎵 Atmospheric Soundtrack System** - Dynamic music for different game states
- **📖 Compelling Story** - Uncover corporate secrets and fight for digital freedom
- **🔐 Educational** - Learn real cybersecurity concepts through gameplay
- **💾 Save System** - Auto-save your progress
- **🎨 Visual Effects** - Matrix rain, glitch text, loading bars, typing animations

---

## 📋 Requirements

- **Python 3.7+**
- **Terminal with UTF-8 support**
- **colorama** (optional, for enhanced cross-platform color support)

---

## 🚀 Installation

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/home-darksec.git
cd home-darksec

# Install dependencies (optional but recommended)
pip install -r requirements.txt

# Run the game
python3 home_darksec.py
```

### Alternative: Using the Play Script

```bash
chmod +x play.sh
./play.sh
```

### Manual Dependency Installation

```bash
pip install colorama
```

---

## 🎯 How to Play

### Starting the Game

```bash
python3 home_darksec.py
```

### Creating Your Character

1. Choose a unique hacker handle (minimum 3 characters)
2. Read the intro story from The Architect
3. Start at Level 1 with basic tools and 500 credits

### Main Menu Options

```
┌─────────────────────────────┐
│  1. View Missions           │
│  2. Character Stats         │
│  3. Black Market            │
│  4. Audio Settings          │
│  5. Disconnect              │
└─────────────────────────────┘
```

- **View Missions** - Browse and accept available hacking contracts
- **Character Stats** - View your level, skills, credits, and inventory
- **Black Market** - Purchase advanced hacking tools and exploits
- **Audio** - Toggle background music on/off
- **Disconnect** - Save and exit the game

---

## 🎮 Gameplay Mechanics

### 🎯 Missions

Complete 5 progressive missions with increasing difficulty:

| Mission | Difficulty | Target | Reward |
|---------|-----------|--------|--------|
| **First Blood** | ★☆☆☆☆ | Corporate Server | ¤500 |
| **Data Heist** | ★★☆☆☆ | Tech Startup | ¤1,000 |
| **Bank Job** | ★★★☆☆ | Banking System | ¤2,500 |
| **Corporate Espionage** | ★★★★☆ | Megacorp R&D | ¤5,000 |
| **Ghost Protocol** | ★★★★★ | Government Surveillance | ¤10,000 |

### 🔓 Hacking Minigames

#### Port Scanning
Identify and exploit vulnerable network ports. Lower port numbers are typically older and more vulnerable.

#### Password Cracking
Use hints to guess passwords within limited attempts. Look for patterns:
- Weak passwords (admin123)
- Leetspeak substitution (p@ssw0rd)
- Keyboard patterns (qwerty2024)

#### Firewall Bypass
Analyze binary sequences and identify the correct pattern to bypass security protocols.

#### SQL Injection
Craft SQL injection payloads to bypass authentication systems:
- `' OR '1'='1`
- `admin' --`
- `' OR 1=1 --`

### 📊 Skills System

Improve your character through 4 skill trees:

- **🎯 Hacking** - Improves exploit success rate
- **👁️ Stealth** - Reduces detection probability
- **🔍 Forensics** - Reveals hidden information
- **🔐 Encryption** - Breaks advanced security

Earn XP from missions and level up to gain skill points.

### 💰 Economy

- **Credits (¤)** - In-game currency earned from missions
- **Black Market** - Purchase tools, exploits, and upgrades
- **Reputation** - Increases with mission success, decreases with failures

---

## 🎨 Game Aesthetics

### Color Scheme

- **CYAN** - Accent color, interactive elements
- **GREEN** - Success messages, positive feedback
- **RED** - Errors, failures, danger
- **YELLOW** - Warnings, important information
- **MAGENTA** - Headers, titles
- **DIM** - System messages, background info

### Visual Effects

- **Matrix Effect** - Falling binary code on mission success
- **Loading Bars** - Animated progress indicators
- **Glitch Text** - Cyberpunk-style text corruption
- **Typing Animation** - Cinematic text display
- **ASCII Boxes** - Framed information displays

---

## 📸 Screenshots

```
> Connecting to target server...
[████████████████████████████] 100%

╔═══════════════════════════════════════╗
║           PORT SCAN RESULTS           ║
╠═══════════════════════════════════════╣
║  Port 22   [SSH]      VULNERABLE      ║
║  Port 80   [HTTP]     PROTECTED       ║
║  Port 443  [HTTPS]    PROTECTED       ║
║  Port 3306 [MySQL]    VULNERABLE      ║
╚═══════════════════════════════════════╝

[✓] Access Granted
```

---

## 💡 Tips & Strategies

1. **Start with easy missions** to build up credits and XP
2. **Invest in tools early** - They provide advantages in harder missions
3. **Read hints carefully** during hacking minigames
4. **Balance your skills** - Don't over-invest in just one area
5. **Failed missions hurt reputation** - Choose wisely
6. **Lower port numbers** are often more vulnerable in port scans
7. **SQL injection** requires understanding the query structure
8. **Binary sequences** show patterns - watch carefully

---

## 🎓 Educational Value

This game introduces real cybersecurity concepts:

- **Port Scanning** - Network reconnaissance technique (nmap)
- **Brute Force Attacks** - Password cracking methodology
- **SQL Injection** - Web application vulnerability (OWASP Top 10)
- **Firewall Evasion** - Security bypass techniques
- **Social Engineering** - Human factor in security

### Learning Outcomes

HOME/DARKSEC is designed to:
- Introduce cybersecurity fundamentals
- Teach pattern recognition and critical thinking
- Demonstrate common security vulnerabilities
- Promote ethical hacking awareness
- Provide hands-on security concepts in a safe environment

**⚠️ Educational Use Only**: This game is for learning purposes. Always practice ethical hacking within legal boundaries.

---

## 🔧 Project Structure

```
home-darksec/
├── home_darksec.py          # Main game file
├── game_extensions.py       # Additional game modules
├── ascii_art.py             # ASCII art and visual effects
├── generate_audio.py        # Audio generation system
├── requirements.txt         # Python dependencies
├── play.sh                  # Launch script
├── sounds/                  # Generated audio files
├── README.md                # This file
├── LICENSE                  # MIT License
└── CONTRIBUTING.md          # Contribution guidelines
```

### Code Architecture

- **Game Engine** - Main controller managing state and flow
- **Player System** - Character stats, inventory, progression
- **Mission System** - Dynamic mission generation and validation
- **Minigame Engine** - Modular hacking challenges
- **Terminal Display** - Enhanced CLI with effects and animations
- **Audio System** - Background music controller

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

### How You Can Help

- 🐛 Report bugs and issues
- 💡 Suggest new features or missions
- 🎨 Improve ASCII art and visual effects
- 📝 Enhance documentation
- 🌍 Add translations
- 🎮 Create new minigames
- 🎵 Improve audio system

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🏆 Achievements

Track your progress:
- ✅ Complete all 5 missions
- ✅ Reach Level 10
- ✅ Earn 10,000 credits
- ✅ Max out all skills
- ✅ Maintain 100+ reputation

---

## 🎵 Soundtrack

The game features a dynamic audio system with different tracks for:

- **Menu** - Dark ambient atmosphere
- **Mission Briefing** - Cyber tension
- **Hacking** - Digital breach intensity
- **Success** - Victory pulse
- **Danger** - Red alert

Toggle audio on/off from the main menu.

---

## 🐛 Troubleshooting

### Colors not displaying correctly

Install colorama for cross-platform color support:
```bash
pip install colorama
```

### Unicode/ASCII art broken

Ensure your terminal supports UTF-8 encoding:
```bash
export LANG=en_US.UTF-8
```

### Game running slowly

The game includes animations. If performance is an issue, you can modify animation delays in the source code.

### Save file issues

Save files are stored as `.darksec_save_<username>.json` in the game directory. If you encounter save issues, check file permissions.

---

## 🔮 Roadmap

Future features planned:

- [ ] Multiplayer cooperative missions
- [ ] Leaderboards
- [ ] More hacking minigames (DDoS simulation, packet analysis)
- [ ] Expanded storyline with branching paths
- [ ] Custom mission editor
- [ ] Achievement system
- [ ] Terminal themes/skins
- [ ] Real audio implementation

---

## 💬 Community

- **Issues**: [GitHub Issues](https://github.com/yourusername/home-darksec/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/home-darksec/discussions)

---

## 📝 Credits

**Created by**: Sinexo
**Genre**: Text-based Adventure, Cyberpunk, Hacking Simulation
**Theme**: Dark Tech, Digital Underground, Cyber Warfare
**Inspired by**: Watch_Dogs, Hacknet, Mr. Robot, Cyberpunk 2077

---

## 🔐 Legal Disclaimer

This game is a work of fiction for entertainment and educational purposes only. It does not encourage or endorse illegal hacking activities. All missions, corporations, and scenarios are fictional.

**Always practice cybersecurity ethically and within legal boundaries.** Unauthorized access to computer systems is illegal and punishable by law.

---

## ⚡ Quick Start

```bash
git clone https://github.com/yourusername/home-darksec.git
cd home-darksec
pip install -r requirements.txt
python3 home_darksec.py
```

**Enter the digital underground. Build your legend. Hack the planet.**

```
> INITIALIZING...
> CONNECTION ESTABLISHED
> WELCOME TO HOME/DARKSEC
```

---

<div align="center">

*The darkness is deep, but there's light at the end... if you can survive.*

**Made with ❤️ and Python**
