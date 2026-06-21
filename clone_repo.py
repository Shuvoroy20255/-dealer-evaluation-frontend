import os
import subprocess

# Define the repository URL provided in your project instructions
REPO_URL = "https://github.com/your-course-repo/dealer-evaluation-frontend.git"

def clone_repository():
    try:
        print(f"Starting git clone for: {REPO_URL}...\n")
        
        # Executes the terminal git clone command
        result = subprocess.run(["git", "clone", REPO_URL], check=True, text=True, capture_output=True)
        
        # Prints the terminal output to ensure success is visible
        print("--- Terminal Output ---")
        print(result.stdout)
        print(result.stderr)
        print("\nRepository cloned successfully!")
        
    except subprocess.CalledProcessError as e:
        print(f"An error occurred while cloning: {e.stderr}")
    except FileNotFoundError:
        print("Error: Git is not installed or not found in your system's PATH.")

if __name__ == "__main__":
    clone_repository()
