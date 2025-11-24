#!/usr/bin/env python3
"""
Cantonese Tone Practice Tool
Practice and master the 6 Cantonese tones with interactive exercises
"""

import random
import os
from datetime import datetime

# Tone examples with common words
TONE_EXAMPLES = {
    1: [
        ("詩", "si1", "poem"),
        ("三", "saam1", "three"),
        ("高", "gou1", "high/tall"),
        ("心", "sam1", "heart"),
        ("天", "tin1", "sky/day"),
        ("分", "fan1", "minute/divide"),
        ("開", "hoi1", "open"),
        ("生", "saang1", "birth/raw"),
    ],
    2: [
        ("史", "si2", "history"),
        ("九", "gau2", "nine"),
        ("好", "hou2", "good"),
        ("手", "sau2", "hand"),
        ("買", "maai5", "buy"),
        ("走", "zau2", "run/walk"),
        ("少", "siu2", "few/little"),
        ("老", "lou5", "old"),
    ],
    3: [
        ("試", "si3", "try/test"),
        ("四", "sei3", "four"),
        ("對", "deoi3", "correct/pair"),
        ("意", "ji3", "meaning"),
        ("去", "heoi3", "go"),
        ("半", "bun3", "half"),
        ("變", "bin3", "change"),
        ("世", "sai3", "world/generation"),
    ],
    4: [
        ("時", "si4", "time"),
        ("隨", "ceoi4", "follow/with"),
        ("賠", "pui4", "compensate"),
        ("平", "ping4", "flat/cheap"),
        ("錢", "cin4", "money"),
        ("明", "ming4", "bright/clear"),
        ("情", "cing4", "feeling/emotion"),
        ("然", "jin4", "thus/so"),
    ],
    5: [
        ("市", "si5", "market"),
        ("五", "ng5", "five"),
        ("我", "ngo5", "I/me"),
        ("你", "nei5", "you"),
        ("馬", "maa5", "horse"),
        ("女", "neoi5", "female/daughter"),
        ("有", "jau5", "have"),
        ("坐", "co5", "sit"),
    ],
    6: [
        ("事", "si6", "matter/affair"),
        ("六", "luk6", "six"),
        ("係", "hai6", "is/yes"),
        ("再", "zoi3", "again"),
        ("大", "daai6", "big"),
        ("自", "zi6", "self"),
        ("二", "ji6", "two"),
        ("地", "dei6", "ground/place"),
    ],
}

TONE_DESCRIPTIONS = {
    1: ("High Level", "55", "🔊 High and flat, like singing a high note steadily"),
    2: ("High Rising", "35", "📈 Start mid, rise to high, like asking a question"),
    3: ("Mid Level", "33", "➡️  Medium pitch, steady and neutral"),
    4: ("Low Falling", "21", "📉 Start low, fall even lower"),
    5: ("Low Rising", "13", "📊 Start very low, rise to medium"),
    6: ("Low Level", "22", "🔉 Low and flat, steady low pitch"),
}


def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')


def display_tone_chart():
    """Display the 6 tones with descriptions"""
    print("\n" + "="*70)
    print("🎵 CANTONESE 6 TONES CHART")
    print("="*70)
    
    for tone_num in range(1, 7):
        name, pitch, description = TONE_DESCRIPTIONS[tone_num]
        print(f"\nTone {tone_num} - {name} ({pitch})")
        print(f"  {description}")
        
        # Show 3 example words
        examples = TONE_EXAMPLES[tone_num][:3]
        print(f"  Examples: ", end="")
        print(" | ".join([f"{char} ({jyut}) = {eng}" for char, jyut, eng in examples]))
    
    print("\n" + "="*70)


def practice_tone(tone_num):
    """Practice a specific tone"""
    examples = TONE_EXAMPLES[tone_num]
    name, pitch, description = TONE_DESCRIPTIONS[tone_num]
    
    print(f"\n{'='*70}")
    print(f"🎯 Practicing Tone {tone_num} - {name} ({pitch})")
    print(f"{'='*70}")
    print(f"{description}\n")
    
    score = 0
    total = len(examples)
    
    for i, (char, jyutping, english) in enumerate(examples, 1):
        print(f"\n--- Word {i}/{total} ---")
        print(f"Character: {char}")
        print(f"Meaning: {english}")
        print(f"Jyutping: {jyutping}")
        
        input("\n▶️  Practice saying this word, then press ENTER...")
        
        print("\n📝 Self-assessment:")
        print("  1 - Needs work")
        print("  2 - Getting there")
        print("  3 - Good!")
        
        while True:
            try:
                rating = input("How did you do? (1-3): ").strip()
                if rating in ['1', '2', '3']:
                    score += int(rating)
                    break
                print("Please enter 1, 2, or 3")
            except:
                print("Please enter 1, 2, or 3")
    
    percentage = (score / (total * 3)) * 100
    print(f"\n{'='*70}")
    print(f"✅ Tone {tone_num} Practice Complete!")
    print(f"Score: {score}/{total * 3} ({percentage:.1f}%)")
    
    if percentage >= 80:
        print("🌟 Excellent! You're mastering this tone!")
    elif percentage >= 60:
        print("👍 Good progress! Keep practicing!")
    else:
        print("💪 Keep going! Practice makes perfect!")
    
    print(f"{'='*70}")


def mixed_tone_quiz(num_questions=10):
    """Quiz with random words from all tones"""
    print(f"\n{'='*70}")
    print(f"🎲 MIXED TONE QUIZ - {num_questions} Questions")
    print(f"{'='*70}\n")
    
    # Collect all words
    all_words = []
    for tone_num, words in TONE_EXAMPLES.items():
        for word in words:
            all_words.append((tone_num, word[0], word[1], word[2]))
    
    # Random sample
    quiz_words = random.sample(all_words, min(num_questions, len(all_words)))
    
    correct = 0
    
    for i, (correct_tone, char, jyutping, english) in enumerate(quiz_words, 1):
        print(f"\n--- Question {i}/{num_questions} ---")
        print(f"Character: {char}")
        print(f"Meaning: {english}")
        
        while True:
            try:
                answer = input("What tone is this? (1-6): ").strip()
                if answer in ['1', '2', '3', '4', '5', '6']:
                    answer = int(answer)
                    break
                print("Please enter a number from 1 to 6")
            except:
                print("Please enter a number from 1 to 6")
        
        if answer == correct_tone:
            print(f"✅ Correct! It's {jyutping}")
            correct += 1
        else:
            print(f"❌ Not quite. It's tone {correct_tone}: {jyutping}")
            name, pitch, desc = TONE_DESCRIPTIONS[correct_tone]
            print(f"   (Tone {correct_tone} is {name} - {desc})")
    
    percentage = (correct / num_questions) * 100
    print(f"\n{'='*70}")
    print(f"🎯 Quiz Complete!")
    print(f"Score: {correct}/{num_questions} ({percentage:.1f}%)")
    
    if percentage >= 80:
        print("🌟 Outstanding! You really know your tones!")
    elif percentage >= 60:
        print("👍 Good job! Keep practicing!")
    else:
        print("💪 Keep studying! The tones will click soon!")
    
    print(f"{'='*70}")
    
    # Save progress
    save_progress(correct, num_questions)


def save_progress(correct, total):
    """Save practice progress to file"""
    progress_file = "../progress/tone_practice_log.txt"
    os.makedirs(os.path.dirname(progress_file), exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    percentage = (correct / total) * 100
    
    with open(progress_file, 'a', encoding='utf-8') as f:
        f.write(f"{timestamp} | Quiz: {correct}/{total} ({percentage:.1f}%)\n")


def main_menu():
    """Display main menu and handle user choice"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("🎵 CANTONESE TONE PRACTICE TOOL")
        print("="*70)
        print("\nWhat would you like to do?\n")
        print("  0 - View Tone Chart")
        print("  1 - Practice Tone 1 (High Level)")
        print("  2 - Practice Tone 2 (High Rising)")
        print("  3 - Practice Tone 3 (Mid Level)")
        print("  4 - Practice Tone 4 (Low Falling)")
        print("  5 - Practice Tone 5 (Low Rising)")
        print("  6 - Practice Tone 6 (Low Level)")
        print("  Q - Mixed Tone Quiz")
        print("  X - Exit")
        print("\n" + "="*70)
        
        choice = input("\nYour choice: ").strip().upper()
        
        if choice == '0':
            display_tone_chart()
            input("\nPress ENTER to continue...")
        elif choice in ['1', '2', '3', '4', '5', '6']:
            practice_tone(int(choice))
            input("\nPress ENTER to continue...")
        elif choice == 'Q':
            try:
                num = input("\nHow many questions? (default 10): ").strip()
                num = int(num) if num else 10
                mixed_tone_quiz(num)
            except:
                mixed_tone_quiz(10)
            input("\nPress ENTER to continue...")
        elif choice == 'X':
            print("\n加油！(gaa1 jau4) Keep practicing! 👋\n")
            break
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press ENTER to continue...")


if __name__ == "__main__":
    main_menu()
