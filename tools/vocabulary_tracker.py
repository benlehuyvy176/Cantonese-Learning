#!/usr/bin/env python3
"""
Cantonese Vocabulary Tracker
Track the characters and words you know, and discover new vocabulary
"""

import json
import os
from datetime import datetime
from collections import defaultdict

VOCAB_FILE = "../progress/vocabulary_progress.json"
KNOWN_CHARS_FILE = "../progress/known_characters.txt"


class VocabularyTracker:
    def __init__(self):
        self.vocab_data = self.load_vocab()
        self.known_chars = self.load_known_chars()
    
    def load_vocab(self):
        """Load vocabulary progress from JSON file"""
        os.makedirs(os.path.dirname(VOCAB_FILE), exist_ok=True)
        
        if os.path.exists(VOCAB_FILE):
            with open(VOCAB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "words": {},  # word -> {added_date, mastery_level, review_count}
            "stats": {
                "total_words": 0,
                "mastered": 0,
                "learning": 0,
                "new": 0
            }
        }
    
    def save_vocab(self):
        """Save vocabulary progress to JSON file"""
        os.makedirs(os.path.dirname(VOCAB_FILE), exist_ok=True)
        with open(VOCAB_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.vocab_data, f, ensure_ascii=False, indent=2)
    
    def load_known_chars(self):
        """Load known characters from file"""
        os.makedirs(os.path.dirname(KNOWN_CHARS_FILE), exist_ok=True)
        
        if os.path.exists(KNOWN_CHARS_FILE):
            with open(KNOWN_CHARS_FILE, 'r', encoding='utf-8') as f:
                chars = f.read().strip()
                return set(char for char in chars if char.strip())
        return set()
    
    def save_known_chars(self):
        """Save known characters to file"""
        os.makedirs(os.path.dirname(KNOWN_CHARS_FILE), exist_ok=True)
        with open(KNOWN_CHARS_FILE, 'w', encoding='utf-8') as f:
            f.write(''.join(sorted(self.known_chars)))
    
    def add_word(self, char, jyutping, english, notes=""):
        """Add a new word to vocabulary"""
        key = f"{char}|{jyutping}"
        
        if key not in self.vocab_data["words"]:
            self.vocab_data["words"][key] = {
                "character": char,
                "jyutping": jyutping,
                "english": english,
                "notes": notes,
                "added_date": datetime.now().strftime("%Y-%m-%d"),
                "mastery_level": 0,  # 0=new, 1=learning, 2=mastered
                "review_count": 0,
                "last_reviewed": None
            }
            
            # Add characters to known set
            for c in char:
                if '\u4e00' <= c <= '\u9fff':  # Chinese character range
                    self.known_chars.add(c)
            
            self._update_stats()
            self.save_vocab()
            self.save_known_chars()
            print(f"✅ Added: {char} ({jyutping}) = {english}")
            return True
        else:
            print(f"ℹ️  Word already exists: {char}")
            return False
    
    def update_mastery(self, char, jyutping, new_level):
        """Update mastery level of a word"""
        key = f"{char}|{jyutping}"
        
        if key in self.vocab_data["words"]:
            old_level = self.vocab_data["words"][key]["mastery_level"]
            self.vocab_data["words"][key]["mastery_level"] = new_level
            self.vocab_data["words"][key]["review_count"] += 1
            self.vocab_data["words"][key]["last_reviewed"] = datetime.now().strftime("%Y-%m-%d")
            
            self._update_stats()
            self.save_vocab()
            
            levels = ["New", "Learning", "Mastered"]
            print(f"✅ Updated {char}: {levels[old_level]} → {levels[new_level]}")
            return True
        else:
            print(f"❌ Word not found: {char}")
            return False
    
    def _update_stats(self):
        """Update vocabulary statistics"""
        stats = {"new": 0, "learning": 0, "mastered": 0}
        
        for word_data in self.vocab_data["words"].values():
            level = word_data["mastery_level"]
            if level == 0:
                stats["new"] += 1
            elif level == 1:
                stats["learning"] += 1
            else:
                stats["mastered"] += 1
        
        self.vocab_data["stats"] = {
            "total_words": len(self.vocab_data["words"]),
            "new": stats["new"],
            "learning": stats["learning"],
            "mastered": stats["mastered"],
            "total_characters": len(self.known_chars)
        }
    
    def display_stats(self):
        """Display vocabulary statistics"""
        stats = self.vocab_data["stats"]
        
        print("\n" + "="*70)
        print("📊 YOUR VOCABULARY PROGRESS")
        print("="*70)
        print(f"\n📝 Total Words Tracked: {stats['total_words']}")
        print(f"✨ New Words: {stats['new']}")
        print(f"📚 Learning: {stats['learning']}")
        print(f"🌟 Mastered: {stats['mastered']}")
        print(f"\n📖 Total Characters Known: {stats.get('total_characters', len(self.known_chars))}")
        
        if stats['total_words'] > 0:
            mastery_pct = (stats['mastered'] / stats['total_words']) * 100
            print(f"🎯 Mastery Rate: {mastery_pct:.1f}%")
        
        print("="*70)
    
    def list_words(self, filter_level=None):
        """List words, optionally filtered by mastery level"""
        levels = {0: "New", 1: "Learning", 2: "Mastered"}
        
        if filter_level is not None:
            words = [(k, v) for k, v in self.vocab_data["words"].items() 
                    if v["mastery_level"] == filter_level]
            print(f"\n📋 {levels[filter_level]} Words ({len(words)}):")
        else:
            words = list(self.vocab_data["words"].items())
            print(f"\n📋 All Words ({len(words)}):")
        
        if not words:
            print("  (none)")
            return
        
        print("\n" + "-"*70)
        for i, (key, data) in enumerate(words, 1):
            level_emoji = ["✨", "📚", "🌟"][data["mastery_level"]]
            print(f"{i}. {level_emoji} {data['character']} ({data['jyutping']}) = {data['english']}")
            if data['notes']:
                print(f"   Note: {data['notes']}")
        print("-"*70)
    
    def review_words(self, mastery_level=None):
        """Interactive review session"""
        if mastery_level is not None:
            words = [(k, v) for k, v in self.vocab_data["words"].items() 
                    if v["mastery_level"] == mastery_level]
            level_name = ["New", "Learning", "Mastered"][mastery_level]
            print(f"\n🔄 Reviewing {level_name} Words ({len(words)} words)")
        else:
            words = list(self.vocab_data["words"].items())
            print(f"\n🔄 Reviewing All Words ({len(words)} words)")
        
        if not words:
            print("No words to review!")
            return
        
        import random
        random.shuffle(words)
        
        for i, (key, data) in enumerate(words, 1):
            print(f"\n--- Word {i}/{len(words)} ---")
            print(f"Character: {data['character']}")
            print(f"Meaning: {data['english']}")
            
            input("\n▶️  Try to pronounce it, then press ENTER to see the answer...")
            print(f"✅ Jyutping: {data['jyutping']}")
            if data['notes']:
                print(f"💡 Note: {data['notes']}")
            
            print("\nHow well do you know this word?")
            print("  0 - New (just learning)")
            print("  1 - Learning (seen it before)")
            print("  2 - Mastered (know it well)")
            
            while True:
                try:
                    rating = input("Rating (0-2): ").strip()
                    if rating in ['0', '1', '2']:
                        self.update_mastery(data['character'], data['jyutping'], int(rating))
                        break
                    print("Please enter 0, 1, or 2")
                except:
                    print("Please enter 0, 1, or 2")
        
        print("\n✅ Review session complete!")
        self.display_stats()
    
    def import_from_essential(self):
        """Import words from the essential vocabulary file"""
        vocab_file = "../vocabulary/essential_vocabulary.md"
        
        if not os.path.exists(vocab_file):
            print("❌ Essential vocabulary file not found!")
            return
        
        print("\n📥 Importing from essential vocabulary...")
        print("This will add all words as 'New' status.")
        confirm = input("Continue? (y/n): ").strip().lower()
        
        if confirm != 'y':
            print("Import cancelled.")
            return
        
        # Simple parser for the markdown tables
        added = 0
        with open(vocab_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line.startswith('|') and '|' in line[1:]:
                    parts = [p.strip() for p in line.split('|')]
                    if len(parts) >= 5 and parts[1] and not parts[1].startswith('-'):
                        # Check if it looks like a data row
                        if '字' not in parts[1] and 'Character' not in parts[1]:
                            char, jyut, mandarin, eng = parts[1:5]
                            if char and jyut and eng:
                                if self.add_word(char, jyut, eng):
                                    added += 1
        
        print(f"\n✅ Imported {added} new words!")
        self.display_stats()


def main_menu():
    """Main menu for vocabulary tracker"""
    tracker = VocabularyTracker()
    
    while True:
        print("\n" + "="*70)
        print("📚 CANTONESE VOCABULARY TRACKER")
        print("="*70)
        print("\nWhat would you like to do?\n")
        print("  1 - View Statistics")
        print("  2 - Add New Word")
        print("  3 - List All Words")
        print("  4 - List Words by Level")
        print("  5 - Review Words")
        print("  6 - Import from Essential Vocabulary")
        print("  X - Exit")
        print("\n" + "="*70)
        
        choice = input("\nYour choice: ").strip().upper()
        
        if choice == '1':
            tracker.display_stats()
            input("\nPress ENTER to continue...")
        
        elif choice == '2':
            print("\n➕ Add New Word")
            char = input("Character(s): ").strip()
            jyut = input("Jyutping: ").strip()
            eng = input("English: ").strip()
            notes = input("Notes (optional): ").strip()
            
            if char and jyut and eng:
                tracker.add_word(char, jyut, eng, notes)
            else:
                print("❌ Character, Jyutping, and English are required!")
            
            input("\nPress ENTER to continue...")
        
        elif choice == '3':
            tracker.list_words()
            input("\nPress ENTER to continue...")
        
        elif choice == '4':
            print("\nFilter by level:")
            print("  0 - New")
            print("  1 - Learning")
            print("  2 - Mastered")
            level = input("Level (0-2): ").strip()
            
            if level in ['0', '1', '2']:
                tracker.list_words(int(level))
            else:
                print("Invalid level!")
            
            input("\nPress ENTER to continue...")
        
        elif choice == '5':
            print("\nReview which words?")
            print("  0 - New")
            print("  1 - Learning")
            print("  2 - Mastered")
            print("  A - All")
            level = input("Choice: ").strip().upper()
            
            if level in ['0', '1', '2']:
                tracker.review_words(int(level))
            elif level == 'A':
                tracker.review_words()
            else:
                print("Invalid choice!")
            
            input("\nPress ENTER to continue...")
        
        elif choice == '6':
            tracker.import_from_essential()
            input("\nPress ENTER to continue...")
        
        elif choice == 'X':
            print("\n加油！(gaa1 jau4) Keep learning! 👋\n")
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press ENTER to continue...")


if __name__ == "__main__":
    main_menu()
