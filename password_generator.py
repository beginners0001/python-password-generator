"""
🔐 Python Password Generator — With Strength Checker
Built by Beginnersly.com | https://www.beginnersly.com/python/password-generator

Features:
- Generate random passwords (8-50 characters)
- Customizable: uppercase, numbers, symbols
- Password strength checker (Weak/Medium/Strong)
- Generate multiple passwords at once
- Menu-driven CLI interface
"""

import random
import string


def generate_password(length=12, use_uppercase=True, use_digits=True, use_special=True):
    """Generate a random password with customizable options."""
    
    # Start with lowercase letters (always included)
    characters = string.ascii_lowercase
    
    # Add character types based on user preference
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    
    # Ensure at least one character from each selected type
    guaranteed = [random.choice(string.ascii_lowercase)]
    if use_uppercase:
        guaranteed.append(random.choice(string.ascii_uppercase))
    if use_digits:
        guaranteed.append(random.choice(string.digits))
    if use_special:
        guaranteed.append(random.choice(string.punctuation))
    
    # Replace first few characters with guaranteed ones and shuffle
    password_list = list(password)
    for i, char in enumerate(guaranteed):
        password_list[i] = char
    random.shuffle(password_list)
    
    return ''.join(password_list)


def check_strength(password):
    """Check password strength and return rating."""
    
    score = 0
    feedback = []
    
    # Length check
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    
    # Character variety checks
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters")
    
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
    
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers")
    
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters (!@#$%)")
    
    # Rating
    if score <= 3:
        strength = "❌ WEAK"
    elif score <= 5:
        strength = "⚠️  MEDIUM"
    else:
        strength = "✅ STRONG"
    
    return strength, score, feedback


def main():
    """Main menu loop."""
    
    print("\n" + "=" * 50)
    print("  🔐 PYTHON PASSWORD GENERATOR")
    print("  Beginnersly.com — Python Projects")
    print("=" * 50)
    
    while True:
        print("\n📋 Menu:")
        print("  1. Generate Password")
        print("  2. Check Password Strength")
        print("  3. Generate Multiple Passwords")
        print("  4. Exit")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == "1":
            # Get user preferences
            try:
                length = int(input("Password length (8-50, default 12): ") or "12")
                length = max(8, min(50, length))
            except ValueError:
                length = 12
            
            use_upper = input("Include uppercase? (y/n, default y): ").lower() != 'n'
            use_digits = input("Include numbers? (y/n, default y): ").lower() != 'n'
            use_special = input("Include symbols? (y/n, default y): ").lower() != 'n'
            
            password = generate_password(length, use_upper, use_digits, use_special)
            strength, score, _ = check_strength(password)
            
            print(f"\n🔑 Generated Password: {password}")
            print(f"📊 Strength: {strength} ({score}/7)")
            print(f"📏 Length: {len(password)} characters")
        
        elif choice == "2":
            password = input("Enter password to check: ")
            strength, score, feedback = check_strength(password)
            
            print(f"\n📊 Strength: {strength} ({score}/7)")
            if feedback:
                print("💡 Suggestions:")
                for tip in feedback:
                    print(f"   • {tip}")
        
        elif choice == "3":
            try:
                count = int(input("How many passwords? (1-10): ") or "5")
                count = max(1, min(10, count))
            except ValueError:
                count = 5
            
            print(f"\n🔑 Generated {count} Passwords:")
            for i in range(count):
                pwd = generate_password(16)
                strength, score, _ = check_strength(pwd)
                print(f"  {i+1}. {pwd}  [{strength}]")
        
        elif choice == "4":
            print("\n👋 Goodbye! Stay secure!")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
