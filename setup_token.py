#!/usr/bin/env python3
"""
Setup script to configure Hugging Face token for Gemma model access
"""
import os
import sys

def setup_hf_token():
    """Setup Hugging Face token"""
    print("🔐 Hugging Face Token Setup")
    print("=" * 50)
    print()
    print("To use the Gemma-2-27B-IT model, you need a Hugging Face token with access to the model.")
    print()
    print("Steps to get your token:")
    print("1. Go to https://huggingface.co/settings/tokens")
    print("2. Create a new token or copy an existing one")
    print("3. Request access to google/gemma-2-27b-it at https://huggingface.co/google/gemma-2-27b-it")
    print("4. Wait for approval (usually takes a few minutes to hours)")
    print()
    
    token = input("Enter your Hugging Face token: ").strip()
    
    if not token:
        print("❌ No token provided. Exiting.")
        return False
    
    # Option 1: Set environment variable
    print("\nChoose how to configure the token:")
    print("1. Set as environment variable (recommended)")
    print("2. Update config.py file")
    
    choice = input("Enter your choice (1 or 2): ").strip()
    
    if choice == "1":
        # Set environment variable
        os.environ["HF_TOKEN"] = token
        
        # Add to shell profile
        shell_profile = None
        if os.path.exists(os.path.expanduser("~/.zshrc")):
            shell_profile = "~/.zshrc"
        elif os.path.exists(os.path.expanduser("~/.bashrc")):
            shell_profile = "~/.bashrc"
        elif os.path.exists(os.path.expanduser("~/.bash_profile")):
            shell_profile = "~/.bash_profile"
        
        if shell_profile:
            with open(os.path.expanduser(shell_profile), "a") as f:
                f.write(f'\n# Hugging Face Token for Roleplay AI\nexport HF_TOKEN="{token}"\n')
            print(f"✅ Token added to {shell_profile}")
            print("🔄 Please run 'source {shell_profile}' or restart your terminal")
        else:
            print("✅ Token set for current session")
            print("⚠️  Add 'export HF_TOKEN=\"{token}\"' to your shell profile for persistence")
            
    elif choice == "2":
        # Update config.py
        try:
            with open("config.py", "r") as f:
                content = f.read()
            
            # Replace the HF_TOKEN line
            updated_content = content.replace(
                'HF_TOKEN = None  # Set this to your Hugging Face token or use environment variable HF_TOKEN',
                f'HF_TOKEN = "{token}"  # Your Hugging Face token'
            )
            
            with open("config.py", "w") as f:
                f.write(updated_content)
            
            print("✅ Token added to config.py")
            
        except Exception as e:
            print(f"❌ Error updating config.py: {e}")
            return False
    else:
        print("❌ Invalid choice. Exiting.")
        return False
    
    print("\n🎉 Setup complete!")
    print("You can now start the server with: python3 run.py")
    return True

if __name__ == "__main__":
    setup_hf_token()