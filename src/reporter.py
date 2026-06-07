import time
from colorama import Fore, Style, init

# Initialize colorama for cross-platform color console outputs
init(autoreset=True)

def check_plagiarism(original_cleaned: str, submitted_sentences: list, algorithm_fn) -> dict:
    """
    Compares each sentence of the submitted document against the original document
    using the provided string matching algorithm.
    
    Args:
        original_cleaned (str): The preprocessed, single-string original text.
        submitted_sentences (list): List of sentence dictionaries from the submitted document.
        algorithm_fn (callable): The search algorithm function (naive_search, kmp_search, or rabin_karp_search).
        
    Returns:
        dict: A results dictionary containing:
              - 'similarity_score': float (0.0 to 100.0)
              - 'total_sentences': int
              - 'plagiarized_count': int
              - 'details': list of sentence match reports
              - 'execution_time_ms': float
    """
    start_time = time.perf_counter()
    
    plagiarized_chars = 0
    total_chars = 0
    plagiarized_count = 0
    details = []
    
    for sentence in submitted_sentences:
        pattern = sentence['cleaned']
        raw = sentence['raw']
        sentence_len = len(raw)
        total_chars += sentence_len
        
        # Search for the cleaned sentence inside the cleaned original text
        matches = algorithm_fn(original_cleaned, pattern)
        
        is_plagiarized = len(matches) > 0
        if is_plagiarized:
            plagiarized_chars += sentence_len
            plagiarized_count += 1
            
        details.append({
            'raw': raw,
            'cleaned': pattern,
            'is_plagiarized': is_plagiarized,
            'match_positions': matches,
            'length': sentence_len
        })
        
    end_time = time.perf_counter()
    execution_time_ms = (end_time - start_time) * 1000
    
    similarity_score = (plagiarized_chars / total_chars * 100) if total_chars > 0 else 0.0
    
    return {
        'similarity_score': round(similarity_score, 2),
        'total_sentences': len(submitted_sentences),
        'plagiarized_count': plagiarized_count,
        'details': details,
        'execution_time_ms': round(execution_time_ms, 3)
    }


def print_console_report(results: dict, original_name: str, submitted_name: str, algo_name: str):
    """
    Prints a beautiful, colorized plagiarism report directly to the terminal.
    """
    score = results['similarity_score']
    
    # Determine color rating for the similarity score
    if score < 15:
        score_color = Fore.GREEN
        status_label = "CLEAN"
    elif score < 50:
        score_color = Fore.YELLOW
        status_label = "MODERATE PLAGIARISM"
    else:
        score_color = Fore.RED
        status_label = "HIGH PLAGIARISM"
        
    print("\n" + "="*60)
    print(f" {Fore.CYAN}{Style.BRIGHT}PLAGIARISM DETECTOR RESULTS{Style.RESET_ALL}")
    print("="*60)
    print(f"Original File:   {original_name}")
    print(f"Submitted File:  {submitted_name}")
    print(f"Algorithm Used:  {algo_name.upper()}")
    print(f"Execution Time:  {results['execution_time_ms']} ms")
    print(f"Matches Found:   {results['plagiarized_count']} / {results['total_sentences']} sentences")
    print("-"*60)
    print(f"Similarity Score: {score_color}{Style.BRIGHT}{score}%{Style.RESET_ALL} ({score_color}{status_label}{Style.RESET_ALL})")
    print("="*60)
    
    print(f"\n{Fore.BLUE}{Style.BRIGHT}--- SENTENCE COMPARISON BREAKDOWN ---{Style.RESET_ALL}\n")
    for idx, sentence in enumerate(results['details'], 1):
        num_prefix = f"[{idx:02d}] "
        if sentence['is_plagiarized']:
            print(f"{Fore.RED}[PLAGIARIZED]{Style.RESET_ALL} {num_prefix}{Fore.RED}{sentence['raw']}")
            print(f"       |-- Cleaned: '{Fore.YELLOW}{sentence['cleaned']}{Style.RESET_ALL}'")
            print(f"       +-- Found at offset(s) in reference: {Fore.CYAN}{sentence['match_positions']}{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.GREEN}[ORIGINAL]   {Style.RESET_ALL} {num_prefix}{Fore.WHITE}{sentence['raw']}\n")
            
    print("="*60)


def generate_file_report(results: dict, original_name: str, submitted_name: str, algo_name: str, output_path: str):
    """
    Writes a detailed comparison report to a text file.
    
    Args:
        results (dict): The analysis results dict.
        original_name (str): Original document filename.
        submitted_name (str): Submitted document filename.
        algo_name (str): The name of the matching algorithm used.
        output_path (str): The destination file path.
    """
    score = results['similarity_score']
    
    if score < 15:
        status_label = "CLEAN"
    elif score < 50:
        status_label = "MODERATE PLAGIARISM"
    else:
        status_label = "HIGH PLAGIARISM"
        
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("                       PLAGIARISM DETECTOR REPORT\n")
        f.write("="*80 + "\n\n")
        f.write(f"Original Document:  {original_name}\n")
        f.write(f"Submitted Document: {submitted_name}\n")
        f.write(f"Algorithm Used:     {algo_name.upper()}\n")
        f.write(f"Execution Time:     {results['execution_time_ms']} ms\n")
        f.write(f"Matched Sentences:  {results['plagiarized_count']} / {results['total_sentences']}\n")
        f.write(f"Similarity Score:   {score}% ({status_label})\n\n")
        f.write("="*80 + "\n")
        f.write("DETAILED COMPARISON BREAKDOWN\n")
        f.write("="*80 + "\n\n")
        
        for idx, sentence in enumerate(results['details'], 1):
            status = "[PLAGIARIZED]" if sentence['is_plagiarized'] else "[ORIGINAL]   "
            f.write(f"{status} Sentence {idx:02d}: {sentence['raw']}\n")
            if sentence['is_plagiarized']:
                f.write(f"  |-- Cleaned: \"{sentence['cleaned']}\"\n")
                f.write(f"  +-- Matches found at character indices in original: {sentence['match_positions']}\n")
            f.write("\n")
            
        f.write("="*80 + "\n")
        f.write("End of Report\n")
