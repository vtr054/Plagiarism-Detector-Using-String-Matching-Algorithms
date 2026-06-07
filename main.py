import argparse
import sys
import os
from colorama import Fore, Style, init

# Ensure the project root is in the path (helps if running from within src or other directories)
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.utils import read_file
from src.preprocessing import clean_text, extract_sentences
from src.matcher import naive_search, kmp_search, rabin_karp_search
from src.reporter import check_plagiarism, print_console_report, generate_file_report

# Initialize colorama
init(autoreset=True)

def main():
    parser = argparse.ArgumentParser(
        description="Plagiarism Detector using String Matching Algorithms (Naive, KMP, Rabin-Karp)."
    )
    parser.add_argument(
        "-o", "--original",
        type=str,
        default="documents/original.txt",
        help="Path to the original/reference document (default: documents/original.txt)"
    )
    parser.add_argument(
        "-s", "--submitted",
        type=str,
        default="documents/submitted.txt",
        help="Path to the submitted/suspect document (default: documents/submitted.txt)"
    )
    parser.add_argument(
        "-a", "--algo",
        type=str,
        choices=["naive", "kmp", "rabin_karp"],
        default="kmp",
        help="String matching algorithm to use: naive, kmp, rabin_karp (default: kmp)"
    )
    parser.add_argument(
        "-out", "--output",
        type=str,
        default="outputs/comparison_report.txt",
        help="Path to save the generated text report (default: outputs/comparison_report.txt)"
    )
    
    args = parser.parse_args()
    
    # Map algorithm choice to matching function
    algo_mapping = {
        "naive": naive_search,
        "kmp": kmp_search,
        "rabin_karp": rabin_karp_search
    }
    
    selected_algo_fn = algo_mapping[args.algo]
    
    print(f"\n{Fore.CYAN}[*] Initializing Plagiarism Detection System...")
    print(f"{Fore.CYAN}[*] Using Algorithm: {args.algo.upper()}")
    
    # Step 1: Read original and submitted documents
    try:
        original_raw = read_file(args.original)
        submitted_raw = read_file(args.submitted)
        print(f"{Fore.GREEN}[+] Successfully loaded input documents.")
    except Exception as e:
        print(f"{Fore.RED}[-] {e}")
        sys.exit(1)
        
    # Step 2: Clean the original text (to search against)
    print(f"{Fore.CYAN}[*] Preprocessing reference document...")
    original_cleaned = clean_text(original_raw)
    
    # Step 3: Extract & clean sentences from the submitted document
    print(f"{Fore.CYAN}[*] Preprocessing and tokenizing student submission...")
    submitted_sentences = extract_sentences(submitted_raw)
    
    if not submitted_sentences:
        print(f"{Fore.YELLOW}[!] The submitted document contains no valid sentences to scan.")
        sys.exit(0)
        
    # Step 4: Perform string matching & similarity score calculation
    print(f"{Fore.CYAN}[*] Running string matching comparisons...")
    analysis_results = check_plagiarism(original_cleaned, submitted_sentences, selected_algo_fn)
    
    # Step 5: Render terminal output report
    print_console_report(
        results=analysis_results,
        original_name=os.path.basename(args.original),
        submitted_name=os.path.basename(args.submitted),
        algo_name=args.algo
    )
    
    # Step 6: Ensure outputs/ folder exists and save report to disk
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        
    try:
        generate_file_report(
            results=analysis_results,
            original_name=os.path.basename(args.original),
            submitted_name=os.path.basename(args.submitted),
            algo_name=args.algo,
            output_path=args.output
        )
        print(f"\n{Fore.GREEN}[+] Detailed report saved to: {Fore.WHITE}{args.output}")
    except Exception as e:
        print(f"{Fore.RED}[-] Failed to save report to file: {e}")

if __name__ == "__main__":
    main()
