import os
import sys
from recommender import TechStackRecommender

# Enable ANSI escape sequences on Windows Command Prompt / PowerShell
def enable_ansi():
    """Enables virtual terminal processing in Windows console for ANSI color codes."""
    if os.name == "nt":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            # STD_OUTPUT_HANDLE = -11
            h_out = kernel32.GetStdHandle(-11)
            if h_out != -1:
                mode = ctypes.c_ulong()
                kernel32.GetConsoleMode(h_out, ctypes.byref(mode))
                # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
                kernel32.SetConsoleMode(h_out, mode.value | 0x0004)
        except Exception:
            pass  # Fall back gracefully if ctypes configuration fails

# ANSI color codes for premium CLI interface styling
RESET = "\033[0m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
GRAY = "\033[90m"

def print_header():
    """Prints a styled header for the recommender tool."""
    print(f"\n{CYAN}{BOLD}================================================================{RESET}")
    print(f"{CYAN}{BOLD}            DECODELABS TECH STACK RECOMMENDER (v1.0)           {RESET}")
    print(f"{CYAN}{BOLD}    -- Content-Based Filtering via TF-IDF & Cosine Similarity -- {RESET}")
    print(f"{CYAN}{BOLD}================================================================{RESET}")
    print(f"{GRAY}Enter at least 3 skills you have, and we will find the top 3 best-{RESET}")
    print(f"{GRAY}matched technical career paths for you with alignment scores.{RESET}\n")

def get_match_status(score: float, is_fallback: bool) -> tuple:
    """
    Returns matching label description and its corresponding color code based on threshold.
    
    Rules:
      - Fallback: Cold-Start Fallback, Magenta
      - Strong Match: >= 70%, Green
      - Moderate Match: >= 40%, Yellow
      - Low Match: > 0%, Gray
      - No Direct Match: 0%, Red
    """
    if is_fallback:
        return "Cold-Start Fallback", MAGENTA
    elif score >= 0.70:
        return "Strong Match", GREEN
    elif score >= 0.40:
        return "Moderate Match", YELLOW
    elif score > 0.0:
        return "Low Match", GRAY
    else:
        return "No Direct Match", RED

def display_results(results: dict):
    """Prints recommendations in a clean, visual ASCII table."""
    recommendations = results["recommendations"]
    is_fallback = results["is_fallback"]
    
    if is_fallback:
        print(f"\n{YELLOW}{BOLD}[!] COLD-START DETECTED:{RESET} {GRAY}None of your input skills matched our database.{RESET}")
        print(f"{GRAY}Displaying default trending technical career roles below.{RESET}\n")
    else:
        print(f"\n{GREEN}{BOLD}[SUCCESS] TOP CAREER RECOMMENDATIONS FOR YOU:{RESET}\n")

    # Column widths configuration: Rank (6), Role (28), Match Score (16), Match Status (23)
    col_widths = [6, 28, 16, 23]
    
    # Print table header top border
    print(f"{CYAN}+{'-'*col_widths[0]}+{'-'*col_widths[1]}+{'-'*col_widths[2]}+{'-'*col_widths[3]}+{RESET}")
    
    # Print header contents
    header_str = (
        f"{CYAN}|{RESET} {BOLD}{'Rank':<4}{RESET} "
        f"{CYAN}|{RESET} {BOLD}{'Career Recommendation':<26}{RESET} "
        f"{CYAN}|{RESET} {BOLD}{'Match Score':<14}{RESET} "
        f"{CYAN}|{RESET} {BOLD}{'Match Status':<21}{RESET} "
        f"{CYAN}|{RESET}"
    )
    print(header_str)
    
    # Print separator line
    print(f"{CYAN}+{'-'*col_widths[0]}+{'-'*col_widths[1]}+{'-'*col_widths[2]}+{'-'*col_widths[3]}+{RESET}")
    
    # Print rows
    for i, rec in enumerate(recommendations, 1):
        role = rec["role"]
        score = rec["score"]
        is_rec_fallback = rec["is_fallback"]
        
        rank_str = f"#{i}"
        score_percent = f"{score * 100:.1f}%"
        status_label, color = get_match_status(score, is_rec_fallback)
        
        # Format padding first to avoid ANSI characters disrupting alignment calculation
        role_padded = f"{role:<26}"
        score_padded = f"{score_percent:<14}"
        status_padded = f"{status_label:<21}"
        
        # Apply ANSI styling
        role_cell = f"{CYAN}{role_padded}{RESET}" if is_rec_fallback else f"{BOLD}{role_padded}{RESET}"
        score_cell = f"{color}{score_padded}{RESET}"
        status_cell = f"{color}{status_padded}{RESET}"
        
        row_str = (
            f"{CYAN}|{RESET} {rank_str:<4} "
            f"{CYAN}|{RESET} {role_cell} "
            f"{CYAN}|{RESET} {score_cell} "
            f"{CYAN}|{RESET} {status_cell} "
            f"{CYAN}|{RESET}"
        )
        print(row_str)
        
    # Print bottom table border
    print(f"{CYAN}+{'-'*col_widths[0]}+{'-'*col_widths[1]}+{'-'*col_widths[2]}+{'-'*col_widths[3]}+{RESET}")
    print()

def main():
    enable_ansi()
    
    try:
        # Load the recommender system
        recommender = TechStackRecommender()
    except Exception as e:
        print(f"{RED}{BOLD}[FATAL ERROR] Could not initialize recommender engine:{RESET} {e}")
        sys.exit(1)
        
    while True:
        print_header()
        
        # Prompt user to input skills
        user_input = input(f"{BOLD}Step 1/4: Enter at least 3 skills you possess (comma-separated):{RESET}\n> ")
        
        # Clean and split input
        skills = [s.strip() for s in user_input.split(",") if s.strip()]
        
        # Check validation constraint
        if len(skills) < 3:
            print(f"\n{RED}{BOLD}[!] INPUT VALIDATION ERROR:{RESET}")
            print(f"{YELLOW}You entered {len(skills)} skill(s). A minimum of 3 skills is required to run calculations.{RESET}")
            print(f"{GRAY}Example input: Python, SQL, Machine Learning{RESET}")
            input(f"\nPress [Enter] to reset and try again...")
            
            # Clear terminal for clean retry loop
            os.system("cls" if os.name == "nt" else "clear")
            continue
            
        print(f"\n{BLUE}[Pipeline] Step 2/4: Ingesting & normalizing user skills...{RESET}")
        print(f"{BLUE}[Pipeline] Step 3/4: Fitting TF-IDF vectors & scoring Cosine Similarity...{RESET}")
        print(f"{BLUE}[Pipeline] Step 4/4: Sorting recommendations & filtering top results...{RESET}")
        
        try:
            results = recommender.recommend(skills)
            display_results(results)
        except Exception as e:
            print(f"\n{RED}{BOLD}[!] RECOMMENDATION ENGINE ERROR:{RESET} {e}")
            
        # Check if user wants to perform another lookup
        choice = input(f"Do you want to run another search? ({BOLD}y{RESET}/{BOLD}n{RESET}): ").strip().lower()
        if choice not in ["y", "yes"]:
            print(f"\n{GREEN}{BOLD}Thank you for using DecodeLabs Tech Stack Recommender. Keep coding and learning!{RESET}\n")
            break
            
        # Reset terminal screen for next clean lookup
        os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":
    main()
