import re

def clean_text(text: str) -> str:
    """
    Cleans a text string for matching by lowercasing, removing 
    all punctuation/special characters, and normalizing whitespace.
    
    Args:
        text (str): Input raw text.
        
    Returns:
        str: Cleaned, lowercase text with single-space separators.
    """
    # Convert to lowercase
    text = text.lower()
    
    # Replace carriage returns, newlines, and tabs with a single space
    text = re.sub(r'[\r\n\t]+', ' ', text)
    
    # Remove all punctuation and special characters (keep words and spaces)
    text = re.sub(r'[^\w\s]', '', text)
    
    # Normalize multiple whitespace characters to a single space
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()

def extract_sentences(text: str) -> list:
    """
    Splits text into sentences, capturing their offsets (start, end),
    raw text representation, and preprocessed/cleaned content.
    
    This is highly useful for pointing out matching sentence positions
    in similarity reports.
    
    Args:
        text (str): The full raw text document.
        
    Returns:
        list: A list of dicts:
              [
                {
                  'raw': str,
                  'cleaned': str,
                  'start': int,
                  'end': int
                }, ...
              ]
    """
    # Regex split that matches segments ending with period, exclamation, or question mark,
    # or the end of the text.
    # Pattern explanation: matches 1 or more characters that are not . ! ?, followed by
    # one or more terminators (. ! ?) or the end of string.
    pattern = re.compile(r'([^.!?\n]+(?:[.!?\n]+|$))')
    
    sentences = []
    for match in pattern.finditer(text):
        raw_sentence = match.group(1)
        
        # Verify the sentence contains actual words/alphanumeric characters (not just spaces/punctuation)
        if re.search(r'\w', raw_sentence):
            cleaned_sentence = clean_text(raw_sentence)
            if cleaned_sentence:
                sentences.append({
                    'raw': raw_sentence.strip(),
                    'cleaned': cleaned_sentence,
                    'start': match.start(),
                    'end': match.end()
                })
                
    return sentences
