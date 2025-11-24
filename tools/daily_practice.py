#!/usr/bin/env python3
"""
Daily Cantonese Practice Tool
Generate personalized daily practice routines with spaced repetition
"""

import json
import os
from datetime import datetime, timedelta
import random

PROGRESS_DIR = "../progress"
VOCAB_FILE = f"{PROGRESS_DIR}/vocabulary_progress.json"
DAILY_LOG_FILE = f"{PROGRESS_DIR}/daily_practice_log.json"
PRACTICE_HISTORY_FILE = f"{PROGRESS_DIR}/practice_history.json"


class DailyPractice:
    def __init__(self):
        self.vocab_data = self.load_vocab()
        self.practice_history = self.load_practice_history()
        self.today = datetime.now().strftime("%Y-%m-%d")
    
    def load_vocab(self):
        """Load vocabulary data"""
        if os.path.exists(VOCAB_FILE):
            with open(VOCAB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"words": {}, "stats": {}}
    
    def load_practice_history(self):
        """Load practice history"""
        os.makedirs(PROGRESS_DIR, exist_ok=True)
        
        if os.path.exists(PRACTICE_HISTORY_FILE):
            with open(PRACTICE_HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"daily_sessions": {}, "streak": 0, "longest_streak": 0}
    
    def save_practice_history(self):
        """Save practice history"""
        os.makedirs(PROGRESS_DIR, exist_ok=True)
        with open(PRACTICE_HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.practice_history, f, ensure_ascii=False, indent=2)
    
    def calculate_streak(self):
        """Calculate current practice streak"""
        if not self.practice_history["daily_sessions"]:
            return 0
        
        dates = sorted(self.practice_history["daily_sessions"].keys(), reverse=True)
        streak = 0
        current_date = datetime.now().date()
        
        for date_str in dates:
            date = datetime.strptime(date_str, "%Y-%m-%d").date()
            expected_date = current_date - timedelta(days=streak)
            
            if date == expected_date:
                streak += 1
            else:
                break
        
        return streak
    
    def generate_daily_routine(self):
        """Generate a personalized daily practice routine"""
        routine = {
            "date": self.today,
            "activities": []
        }
        
        # 1. Tone Practice (5-10 minutes)
        routine["activities"].append({
            "type": "tone_practice",
            "title": "🎵 Tone Practice",
            "duration": "5-10 minutes",
            "description": "Practice the 6 Cantonese tones",
            "command": "python tools/tone_practice.py",
            "details": "Focus on distinguishing between similar tones (1 vs 3, 4 vs 6)"
        })
        
        # 2. Vocabulary Review (10-15 minutes)
        words_to_review = self.select_words_for_review()
        routine["activities"].append({
            "type": "vocabulary_review",
            "title": "📚 Vocabulary Review",
            "duration": "10-15 minutes",
            "description": f"Review {len(words_to_review)} words using spaced repetition",
            "command": "python tools/vocabulary_tracker.py",
            "words": words_to_review
        })
        
        # 3. Speaking Practice (10-15 minutes)
        routine["activities"].append({
            "type": "speaking_practice",
            "title": "🎤 Speaking Practice",
            "duration": "10-15 minutes",
            "description": "Practice pronunciation with speech recognition",
            "command": "python tools/speaking_practice.py",
            "details": "Start with beginner phrases, focus on clear pronunciation"
        })
        
        # 4. Reading Practice (10 minutes)
        reading_level = self.determine_reading_level()
        routine["activities"].append({
            "type": "reading_practice",
            "title": "📖 Reading Practice",
            "duration": "10 minutes",
            "description": f"Read {reading_level} level dialogues/stories",
            "file": f"reading_practice/{reading_level}",
            "details": "Read aloud, then silently. Check comprehension questions."
        })
        
        # 5. New Vocabulary (5 minutes)
        new_words = self.suggest_new_words(5)
        routine["activities"].append({
            "type": "new_vocabulary",
            "title": "✨ Learn New Words",
            "duration": "5 minutes",
            "description": "Add 5 new words to your vocabulary",
            "words": new_words
        })
        
        # Calculate total time
        total_time = "40-55 minutes"
        routine["total_duration"] = total_time
        
        return routine
    
    def select_words_for_review(self, count=10):
        """Select words for review using spaced repetition"""
        if not self.vocab_data["words"]:
            return ["Start by importing vocabulary from essential_vocabulary.md!"]
        
        words = []
        
        # Prioritize words that need review (haven't been reviewed recently)
        for key, data in self.vocab_data["words"].items():
            days_since_review = 999
            if data.get("last_reviewed"):
                last_review = datetime.strptime(data["last_reviewed"], "%Y-%m-%d")
                days_since_review = (datetime.now() - last_review).days
            
            # Spaced repetition intervals based on mastery
            mastery = data.get("mastery_level", 0)
            if mastery == 0:  # New words - review daily
                if days_since_review >= 1:
                    words.append((key, data, days_since_review))
            elif mastery == 1:  # Learning - review every 3 days
                if days_since_review >= 3:
                    words.append((key, data, days_since_review))
            else:  # Mastered - review every 7 days
                if days_since_review >= 7:
                    words.append((key, data, days_since_review))
        
        # Sort by days since review (most overdue first)
        words.sort(key=lambda x: x[2], reverse=True)
        
        # Select top words
        selected = []
        for key, data, _ in words[:count]:
            selected.append({
                "character": data["character"],
                "jyutping": data["jyutping"],
                "english": data["english"]
            })
        
        return selected[:count] if selected else ["No words need review today! Add more vocabulary."]
    
    def determine_reading_level(self):
        """Determine appropriate reading level based on vocabulary"""
        stats = self.vocab_data.get("stats", {})
        total_words = stats.get("total_words", 0)
        mastered = stats.get("mastered", 0)
        
        if total_words < 50:
            return "level_1_simple_dialogues.md"
        elif mastered < 100:
            return "level_2_daily_life.md"
        else:
            return "level_2_daily_life.md"  # Can add more levels later
    
    def suggest_new_words(self, count=5):
        """Suggest new words to learn"""
        # Common beginner words
        suggestions = [
            {"char": "食飯", "jyut": "sik6 faan6", "eng": "eat (meal)"},
            {"char": "飲水", "jyut": "jam2 seoi2", "eng": "drink water"},
            {"char": "屋企", "jyut": "uk1 kei2", "eng": "home"},
            {"char": "返學", "jyut": "faan1 hok6", "eng": "go to school"},
            {"char": "瞓覺", "jyut": "fan3 gaau3", "eng": "sleep"},
            {"char": "起身", "jyut": "hei2 san1", "eng": "get up"},
            {"char": "行街", "jyut": "haang4 gaai1", "eng": "go shopping"},
            {"char": "睇書", "jyut": "tai2 syu1", "eng": "read (books)"},
        ]
        
        # Filter out words already in vocabulary
        known_chars = set()
        for data in self.vocab_data.get("words", {}).values():
            known_chars.add(data["character"])
        
        new_suggestions = [w for w in suggestions if w["char"] not in known_chars]
        
        return random.sample(new_suggestions, min(count, len(new_suggestions))) if new_suggestions else suggestions[:count]
    
    def display_routine(self, routine):
        """Display today's practice routine"""
        print("\n" + "="*70)
        print(f"📅 DAILY CANTONESE PRACTICE - {routine['date']}")
        print("="*70)
        
        # Show streak
        streak = self.calculate_streak()
        if streak > 0:
            print(f"\n🔥 Current Streak: {streak} days")
            if streak >= 7:
                print("🌟 Amazing! You're building a great habit!")
        
        print(f"\n⏱️  Total Time: {routine['total_duration']}")
        print("\n📋 Today's Activities:\n")
        
        for i, activity in enumerate(routine["activities"], 1):
            print(f"{i}. {activity['title']} ({activity['duration']})")
            print(f"   {activity['description']}")
            
            if activity["type"] == "vocabulary_review" and isinstance(activity.get("words"), list):
                if activity["words"] and isinstance(activity["words"][0], dict):
                    print("   Words to review:")
                    for word in activity["words"][:3]:  # Show first 3
                        print(f"     • {word['character']} ({word['jyutping']}) = {word['english']}")
                    if len(activity["words"]) > 3:
                        print(f"     ... and {len(activity['words']) - 3} more")
                else:
                    print(f"   {activity['words'][0]}")
            
            if activity["type"] == "new_vocabulary":
                if isinstance(activity["words"], list) and activity["words"]:
                    if isinstance(activity["words"][0], dict):
                        print("   Suggested words:")
                        for word in activity["words"]:
                            print(f"     • {word['char']} ({word['jyut']}) = {word['eng']}")
            
            if "command" in activity:
                print(f"   💻 Run: {activity['command']}")
            
            if "details" in activity:
                print(f"   💡 {activity['details']}")
            
            print()
        
        print("="*70)
    
    def mark_session_complete(self):
        """Mark today's practice session as complete"""
        if self.today not in self.practice_history["daily_sessions"]:
            self.practice_history["daily_sessions"][self.today] = {
                "completed": True,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Update streak
            streak = self.calculate_streak()
            self.practice_history["streak"] = streak
            self.practice_history["longest_streak"] = max(
                streak,
                self.practice_history.get("longest_streak", 0)
            )
            
            self.save_practice_history()
            
            print("\n✅ Today's practice session marked as complete!")
            print(f"🔥 Current streak: {streak} days")
            
            if streak == 7:
                print("🎉 Congratulations! You've practiced for a full week!")
            elif streak == 30:
                print("🏆 Incredible! 30-day streak achieved!")
            elif streak % 10 == 0 and streak > 0:
                print(f"🌟 {streak} days! You're doing amazing!")
        else:
            print("\n✅ You've already completed today's practice!")
    
    def view_progress_summary(self):
        """Display practice progress summary"""
        print("\n" + "="*70)
        print("📊 PRACTICE PROGRESS SUMMARY")
        print("="*70)
        
        streak = self.calculate_streak()
        print(f"\n🔥 Current Streak: {streak} days")
        print(f"🏆 Longest Streak: {self.practice_history.get('longest_streak', 0)} days")
        print(f"📅 Total Practice Days: {len(self.practice_history['daily_sessions'])} days")
        
        # Vocabulary stats
        stats = self.vocab_data.get("stats", {})
        if stats:
            print(f"\n📚 Vocabulary Progress:")
            print(f"   Total Words: {stats.get('total_words', 0)}")
            print(f"   Mastered: {stats.get('mastered', 0)}")
            print(f"   Learning: {stats.get('learning', 0)}")
            print(f"   New: {stats.get('new', 0)}")
            print(f"   Characters Known: {stats.get('total_characters', 0)}")
        
        # Recent practice days
        recent = sorted(self.practice_history["daily_sessions"].keys(), reverse=True)[:7]
        if recent:
            print(f"\n📆 Recent Practice Days:")
            for date in recent:
                print(f"   ✓ {date}")
        
        print("\n" + "="*70)


def main_menu():
    """Main menu for daily practice"""
    practice = DailyPractice()
    
    while True:
        print("\n" + "="*70)
        print("📅 DAILY CANTONESE PRACTICE")
        print("="*70)
        print("\nWhat would you like to do?\n")
        print("  1 - View Today's Practice Routine")
        print("  2 - Mark Today's Practice Complete")
        print("  3 - View Progress Summary")
        print("  4 - Quick Practice (15 minutes)")
        print("  X - Exit")
        print("\n" + "="*70)
        
        choice = input("\nYour choice: ").strip().upper()
        
        if choice == '1':
            routine = practice.generate_daily_routine()
            practice.display_routine(routine)
            input("\nPress ENTER to continue...")
        
        elif choice == '2':
            practice.mark_session_complete()
            input("\nPress ENTER to continue...")
        
        elif choice == '3':
            practice.view_progress_summary()
            input("\nPress ENTER to continue...")
        
        elif choice == '4':
            print("\n⚡ QUICK PRACTICE (15 minutes)")
            print("\nSuggested activities:")
            print("  1. Tone practice (5 min) - Run: python tools/tone_practice.py")
            print("  2. Review 5 words (5 min) - Run: python tools/vocabulary_tracker.py")
            print("  3. Speak 3 phrases (5 min) - Run: python tools/speaking_practice.py")
            input("\nPress ENTER to continue...")
        
        elif choice == 'X':
            print("\n加油！(gaa1 jau4) See you tomorrow! 👋")
            print("💡 Tip: Consistency is key! Practice a little every day.\n")
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press ENTER to continue...")


if __name__ == "__main__":
    main_menu()
