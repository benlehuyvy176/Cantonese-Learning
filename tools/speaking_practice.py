#!/usr/bin/env python3
"""
Cantonese Speaking Practice Tool
Practice pronunciation with speech recognition and get feedback
Requires: pip install SpeechRecognition pyaudio
"""

import speech_recognition as sr
import json
import os
from datetime import datetime
from difflib import SequenceMatcher

# Sample phrases for practice
PRACTICE_PHRASES = {
    "beginner": [
        {"char": "你好", "jyut": "nei5 hou2", "eng": "Hello", "audio": "nei hou"},
        {"char": "多謝", "jyut": "do1 ze6", "eng": "Thank you", "audio": "do ze"},
        {"char": "早晨", "jyut": "zou2 san4", "eng": "Good morning", "audio": "zou san"},
        {"char": "再見", "jyut": "zoi3 gin3", "eng": "Goodbye", "audio": "zoi gin"},
        {"char": "我係Ben", "jyut": "ngo5 hai6 Ben", "eng": "I am Ben", "audio": "ngo hai Ben"},
        {"char": "你好嗎", "jyut": "nei5 hou2 maa3", "eng": "How are you?", "audio": "nei hou ma"},
        {"char": "我好好", "jyut": "ngo5 hou2 hou2", "eng": "I'm very good", "audio": "ngo hou hou"},
        {"char": "唔該", "jyut": "m4 goi1", "eng": "Thank you/Excuse me", "audio": "m goi"},
    ],
    "intermediate": [
        {"char": "今日天氣好好", "jyut": "gam1 jat6 tin1 hei3 hou2 hou2", "eng": "Today's weather is very good", "audio": "gam jat tin hei hou hou"},
        {"char": "我想食飯", "jyut": "ngo5 soeng2 sik6 faan6", "eng": "I want to eat", "audio": "ngo soeng sik faan"},
        {"char": "呢度係邊度", "jyut": "ni1 dou6 hai6 bin1 dou6", "eng": "Where is this place?", "audio": "ni dou hai bin dou"},
        {"char": "幾多錢", "jyut": "gei2 do1 cin4", "eng": "How much?", "audio": "gei do chin"},
        {"char": "我唔明白", "jyut": "ngo5 m4 ming4 baak6", "eng": "I don't understand", "audio": "ngo m ming baak"},
    ]
}

PROGRESS_FILE = "../progress/speaking_practice_log.json"


class SpeakingPractice:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.progress = self.load_progress()
        
        # Adjust for ambient noise
        print("🎤 Calibrating microphone for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("✅ Microphone ready!\n")
    
    def load_progress(self):
        """Load speaking practice progress"""
        os.makedirs(os.path.dirname(PROGRESS_FILE), exist_ok=True)
        
        if os.path.exists(PROGRESS_FILE):
            with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"sessions": [], "phrase_attempts": {}}
    
    def save_progress(self):
        """Save speaking practice progress"""
        os.makedirs(os.path.dirname(PROGRESS_FILE), exist_ok=True)
        with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.progress, f, ensure_ascii=False, indent=2)
    
    def listen_and_recognize(self, language="zh-HK"):
        """Listen to user's speech and convert to text"""
        try:
            print("🎤 Listening... (speak now)")
            
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            print("🔄 Processing...")
            
            # Try to recognize with Cantonese
            try:
                text = self.recognizer.recognize_google(audio, language=language)
                return text, True
            except sr.UnknownValueError:
                return None, False
            except sr.RequestError as e:
                print(f"❌ Could not request results from speech service: {e}")
                return None, False
                
        except sr.WaitTimeoutError:
            print("⏱️  No speech detected. Please try again.")
            return None, False
        except Exception as e:
            print(f"❌ Error: {e}")
            return None, False
    
    def calculate_similarity(self, text1, text2):
        """Calculate similarity between two strings"""
        return SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    def practice_phrase(self, phrase_data):
        """Practice a single phrase"""
        char = phrase_data["char"]
        jyut = phrase_data["jyut"]
        eng = phrase_data["eng"]
        expected = phrase_data.get("audio", jyut)
        
        print(f"\n{'='*70}")
        print(f"📝 Practice Phrase")
        print(f"{'='*70}")
        print(f"\nCharacters: {char}")
        print(f"Jyutping:   {jyut}")
        print(f"Meaning:    {eng}")
        print(f"\n💡 Try to pronounce: {jyut}")
        
        input("\nPress ENTER when ready to speak...")
        
        # Record and recognize
        recognized_text, success = self.listen_and_recognize()
        
        if success and recognized_text:
            print(f"\n✅ You said: {recognized_text}")
            
            # Check similarity with expected character
            similarity = self.calculate_similarity(recognized_text, char)
            
            # Also check romanization similarity
            if expected:
                rom_similarity = self.calculate_similarity(recognized_text, expected)
                similarity = max(similarity, rom_similarity)
            
            # Provide feedback
            if similarity >= 0.8:
                feedback = "🌟 Excellent! Great pronunciation!"
                score = 3
            elif similarity >= 0.5:
                feedback = "👍 Good! Keep practicing for better accuracy."
                score = 2
            else:
                feedback = "💪 Keep trying! Listen carefully to the tones."
                score = 1
            
            print(f"\n{feedback}")
            print(f"Similarity: {similarity*100:.1f}%")
            
            # Log the attempt
            self.log_attempt(char, recognized_text, score)
            
            return score
        else:
            print("\n❌ Could not recognize speech. Please try again.")
            print("💡 Tips:")
            print("   - Speak clearly and at a moderate pace")
            print("   - Make sure you're in a quiet environment")
            print("   - Check your microphone is working")
            return 0
    
    def log_attempt(self, phrase, recognized, score):
        """Log a practice attempt"""
        phrase_key = phrase
        
        if phrase_key not in self.progress["phrase_attempts"]:
            self.progress["phrase_attempts"][phrase_key] = {
                "total_attempts": 0,
                "successful_attempts": 0,
                "best_score": 0,
                "last_attempt": None
            }
        
        data = self.progress["phrase_attempts"][phrase_key]
        data["total_attempts"] += 1
        if score >= 2:
            data["successful_attempts"] += 1
        data["best_score"] = max(data["best_score"], score)
        data["last_attempt"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self.save_progress()
    
    def practice_session(self, level="beginner", num_phrases=5):
        """Run a practice session"""
        phrases = PRACTICE_PHRASES.get(level, PRACTICE_PHRASES["beginner"])
        
        print(f"\n{'='*70}")
        print(f"🎯 SPEAKING PRACTICE SESSION - {level.upper()}")
        print(f"{'='*70}")
        print(f"\nYou will practice {min(num_phrases, len(phrases))} phrases.")
        print("Speak clearly into your microphone when prompted.\n")
        
        import random
        selected = random.sample(phrases, min(num_phrases, len(phrases)))
        
        total_score = 0
        max_score = len(selected) * 3
        
        for i, phrase in enumerate(selected, 1):
            print(f"\n--- Phrase {i}/{len(selected)} ---")
            score = self.practice_phrase(phrase)
            total_score += score
            
            if i < len(selected):
                cont = input("\nContinue to next phrase? (y/n): ").strip().lower()
                if cont != 'y':
                    break
        
        # Session summary
        percentage = (total_score / max_score) * 100 if max_score > 0 else 0
        
        print(f"\n{'='*70}")
        print(f"✅ SESSION COMPLETE!")
        print(f"{'='*70}")
        print(f"Score: {total_score}/{max_score} ({percentage:.1f}%)")
        
        if percentage >= 80:
            print("🌟 Outstanding! Your pronunciation is excellent!")
        elif percentage >= 60:
            print("👍 Great job! Keep practicing!")
        else:
            print("💪 Good effort! Daily practice will improve your tones!")
        
        print(f"{'='*70}")
        
        # Log session
        self.progress["sessions"].append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "level": level,
            "score": total_score,
            "max_score": max_score,
            "percentage": percentage
        })
        self.save_progress()
    
    def view_progress(self):
        """View speaking practice progress"""
        print(f"\n{'='*70}")
        print("📊 SPEAKING PRACTICE PROGRESS")
        print(f"{'='*70}")
        
        if not self.progress["sessions"]:
            print("\nNo practice sessions yet. Start practicing!")
            return
        
        print(f"\n📝 Total Sessions: {len(self.progress['sessions'])}")
        
        # Recent sessions
        print("\n🕒 Recent Sessions:")
        for session in self.progress["sessions"][-5:]:
            date = session["date"]
            level = session["level"]
            score = session["score"]
            max_score = session["max_score"]
            pct = session["percentage"]
            print(f"  {date} | {level:12} | {score}/{max_score} ({pct:.1f}%)")
        
        # Phrase statistics
        print(f"\n📚 Phrases Practiced: {len(self.progress['phrase_attempts'])}")
        
        if self.progress["phrase_attempts"]:
            print("\n🏆 Top Performing Phrases:")
            sorted_phrases = sorted(
                self.progress["phrase_attempts"].items(),
                key=lambda x: (x[1]["best_score"], x[1]["successful_attempts"]),
                reverse=True
            )
            
            for phrase, data in sorted_phrases[:5]:
                score = data["best_score"]
                attempts = data["total_attempts"]
                success = data["successful_attempts"]
                print(f"  {phrase:10} | Best: {'⭐'*score:9} | {success}/{attempts} successful")
        
        print(f"{'='*70}")


def main_menu():
    """Main menu for speaking practice"""
    print("\n🎤 Initializing Speaking Practice Tool...")
    print("⚠️  Make sure your microphone is connected and working!")
    
    try:
        practice = SpeakingPractice()
    except Exception as e:
        print(f"\n❌ Error initializing microphone: {e}")
        print("\nPlease ensure:")
        print("  1. Your microphone is connected")
        print("  2. You have installed: pip install SpeechRecognition pyaudio")
        print("  3. You have granted microphone permissions")
        return
    
    while True:
        print("\n" + "="*70)
        print("🎤 CANTONESE SPEAKING PRACTICE")
        print("="*70)
        print("\nWhat would you like to do?\n")
        print("  1 - Beginner Practice Session")
        print("  2 - Intermediate Practice Session")
        print("  3 - Practice Single Phrase")
        print("  4 - View Progress")
        print("  5 - Test Microphone")
        print("  X - Exit")
        print("\n" + "="*70)
        
        choice = input("\nYour choice: ").strip().upper()
        
        if choice == '1':
            num = input("\nHow many phrases? (default 5): ").strip()
            num = int(num) if num.isdigit() else 5
            practice.practice_session("beginner", num)
            input("\nPress ENTER to continue...")
        
        elif choice == '2':
            num = input("\nHow many phrases? (default 5): ").strip()
            num = int(num) if num.isdigit() else 5
            practice.practice_session("intermediate", num)
            input("\nPress ENTER to continue...")
        
        elif choice == '3':
            print("\nAvailable phrases:")
            all_phrases = []
            for level, phrases in PRACTICE_PHRASES.items():
                for phrase in phrases:
                    all_phrases.append(phrase)
            
            for i, phrase in enumerate(all_phrases, 1):
                print(f"  {i}. {phrase['char']} - {phrase['eng']}")
            
            try:
                idx = int(input("\nChoose phrase number: ").strip()) - 1
                if 0 <= idx < len(all_phrases):
                    practice.practice_phrase(all_phrases[idx])
                else:
                    print("Invalid number!")
            except:
                print("Invalid input!")
            
            input("\nPress ENTER to continue...")
        
        elif choice == '4':
            practice.view_progress()
            input("\nPress ENTER to continue...")
        
        elif choice == '5':
            print("\n🎤 Testing microphone...")
            print("Say something in Cantonese or English...")
            text, success = practice.listen_and_recognize(language="zh-HK")
            if success:
                print(f"✅ Microphone working! Recognized: {text}")
            else:
                print("❌ Could not recognize speech. Check your microphone.")
            input("\nPress ENTER to continue...")
        
        elif choice == 'X':
            print("\n加油！(gaa1 jau4) Keep practicing your pronunciation! 👋\n")
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press ENTER to continue...")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("\nIf you're having issues with the microphone:")
        print("  pip install SpeechRecognition pyaudio")
