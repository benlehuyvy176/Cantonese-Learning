# Installation & Setup Guide

## 🎯 Quick Start

Your Cantonese learning system is ready! Here's how to get started:

## 📦 Prerequisites

### Required Software
- **Python 3.7+** (for the interactive tools)
- **pip** (Python package manager)

### Check Python Installation
```bash
python3 --version
# or
python --version
```

## 🔧 Installing Required Packages

### For All Tools (except speaking practice)
No additional packages needed! The tone practice, vocabulary tracker, reading practice, and daily practice tools work with standard Python.

### For Speaking Practice Tool (Optional)
The speaking practice tool requires speech recognition capabilities:

```bash
# Install required packages
pip install SpeechRecognition pyaudio

# On Linux, you may also need:
sudo apt-get install python3-pyaudio portaudio19-dev

# On macOS with Homebrew:
brew install portaudio
pip install pyaudio
```

**Note**: If you have trouble installing pyaudio, you can skip the speaking practice tool and use all other tools without any issues!

## 🚀 Getting Started

### 1. Start with the Main README
Open and read: `README.md`

### 2. Begin Lesson 1
```bash
# Open the first lesson
cat lessons/lesson_01_tones_and_pronunciation.md
# or open it in your text editor
```

### 3. Try the Tone Practice Tool
```bash
cd tools
python3 tone_practice.py
```

### 4. Set Up Your Vocabulary Tracker
```bash
cd tools
python3 vocabulary_tracker.py

# Inside the tool:
# - Press 6 to import essential vocabulary
# - Then press 1 to view your stats
```

### 5. View Your Daily Practice Routine
```bash
cd tools
python3 daily_practice.py
```

## 📚 Tool Overview

### 1. **Tone Practice** (`tools/tone_practice.py`)
- Practice the 6 Cantonese tones
- Self-assessment quizzes
- Track your progress
- **No installation required**

```bash
python3 tone_practice.py
```

### 2. **Vocabulary Tracker** (`tools/vocabulary_tracker.py`)
- Track words and characters you know
- Import from essential vocabulary list
- Review with spaced repetition
- Monitor your progress
- **No installation required**

```bash
python3 vocabulary_tracker.py
```

### 3. **Speaking Practice** (`tools/speaking_practice.py`)
- Practice pronunciation with speech recognition
- Get real-time feedback
- Track speaking progress
- **Requires: SpeechRecognition, pyaudio**

```bash
# First install dependencies (see above)
python3 speaking_practice.py
```

### 4. **Daily Practice** (`tools/daily_practice.py`)
- Generate personalized daily routines
- Spaced repetition system
- Track your practice streak
- View progress summary
- **No installation required**

```bash
python3 daily_practice.py
```

## 🎓 Recommended Learning Path

### Week 1: Foundations
**Daily: 30-40 minutes**
1. ✅ Read Lesson 1 (Tones & Pronunciation)
2. ✅ Practice tones for 10 minutes (tone_practice.py)
3. ✅ Import essential vocabulary (vocabulary_tracker.py)
4. ✅ Read Level 1 dialogues
5. ✅ Review 10 words daily

### Week 2-4: Building Vocabulary
**Daily: 40-50 minutes**
1. ✅ Tone practice (5-10 min)
2. ✅ Learn 5 new words (5 min)
3. ✅ Review existing vocabulary (10-15 min)
4. ✅ Speaking practice (10-15 min) - if available
5. ✅ Reading practice (10 min)

### Month 2+: Consistency
**Daily: 45-60 minutes**
1. ✅ Use `daily_practice.py` to generate your routine
2. ✅ Follow the personalized schedule
3. ✅ Mark completion to build your streak
4. ✅ Gradually increase difficulty

## 💡 Tips for Success

### 1. **Consistency Over Intensity**
- 30 minutes daily > 3 hours once a week
- Use the daily practice tool to build a streak
- Even 15 minutes is valuable!

### 2. **Focus on Tones First**
- Cantonese tones are crucial for meaning
- Practice tones daily for at least 2 weeks
- Don't rush to vocabulary if tones aren't clear

### 3. **Use Spaced Repetition**
- Review words before you forget them
- The vocabulary tracker handles this automatically
- Trust the system!

### 4. **Speak Out Loud**
- Always practice pronunciation aloud
- Use the speaking practice tool if available
- Record yourself and listen back

### 5. **Immerse Yourself**
- Watch Cantonese movies/TV with subtitles
- Listen to Cantonese music
- Try to think in Cantonese during practice

## 🛠️ Troubleshooting

### Python not found
```bash
# Try python3 instead of python
python3 --version

# Or install Python from python.org
```

### Cannot install pyaudio
- Skip the speaking practice tool for now
- All other tools work without it
- You can add it later when you resolve the issue

### Tools not working
```bash
# Make sure you're in the tools directory
cd /home/ben/Documents/Personal_Stuff/Cantonese/tools

# Check file permissions
ls -la

# If needed, make executable
chmod +x *.py
```

### File encoding issues
- Make sure your terminal supports UTF-8
- The tools should handle Chinese characters automatically

## 📞 Need Help?

### Resources
- **Jyutping Guide**: http://www.lshk.org/jyutping
- **Cantonese Dictionary**: https://words.hk
- **Pronunciation Videos**: Search "Cantonese tones" on YouTube

### Common Issues
1. **Tones sound the same**: Keep practicing! It takes time
2. **Can't remember vocabulary**: Use spaced repetition consistently
3. **Pronunciation feedback not accurate**: The speech recognition does its best, but native speaker feedback is ideal

## 🎯 Your First Session (Right Now!)

Let's do a quick 15-minute practice session:

```bash
# 1. Start tone practice (5 minutes)
cd tools
python3 tone_practice.py
# Choose option 0 to view the tone chart
# Then try option Q for a quiz

# 2. Set up vocabulary (5 minutes)
python3 vocabulary_tracker.py
# Press 6 to import essential vocabulary
# Press 1 to see your stats

# 3. View your daily routine (2 minutes)
python3 daily_practice.py
# Press 1 to see today's practice plan

# 4. Start reading (3 minutes)
cd ../reading_practice
cat level_1_simple_dialogues.md
# Or open in your editor and read the first dialogue
```

## 🌟 Ready to Begin?

```bash
# Start here:
cd /home/ben/Documents/Personal_Stuff/Cantonese
python3 tools/daily_practice.py
```

加油！(gaa1 jau4) You've got this! 🚀
