def naive_search(text: str, pattern: str) -> list:
    """
    Performs Naive string matching.
    Time Complexity: O(N * M) worst case, where N = len(text), M = len(pattern).
    Space Complexity: O(1) auxiliary.
    
    Args:
        text (str): The document corpus to search in.
        pattern (str): The search pattern (sentence).
        
    Returns:
        list: A list of starting indices where pattern matches text.
    """
    n = len(text)
    m = len(pattern)
    indices = []
    
    if m == 0 or n < m:
        return indices
        
    # Slide pattern over text one by one
    for i in range(n - m + 1):
        j = 0
        # Check for pattern match at current index
        while j < m and text[i + j] == pattern[j]:
            j += 1
            
        # If pattern matches, record index
        if j == m:
            indices.append(i)
            
    return indices


def compute_lps(pattern: str) -> list:
    """
    Computes the Longest Prefix Suffix (LPS) table for KMP.
    lps[i] stores the length of the longest proper prefix of pattern[0..i]
    that is also a suffix of pattern[0..i].
    
    Args:
        pattern (str): The pattern string.
        
    Returns:
        list: Precomputed LPS array of size len(pattern).
    """
    m = len(pattern)
    lps = [0] * m
    length = 0  # Length of the previous longest prefix suffix
    i = 1
    
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                # Fallback to the previous longest prefix suffix
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> list:
    """
    Performs Knuth-Morris-Pratt (KMP) string matching.
    Time Complexity: O(N + M) worst case.
    Space Complexity: O(M) auxiliary (for the LPS array).
    
    Args:
        text (str): The document corpus to search in.
        pattern (str): The search pattern.
        
    Returns:
        list: A list of starting indices where pattern matches text.
    """
    n = len(text)
    m = len(pattern)
    indices = []
    
    if m == 0 or n < m:
        return indices
        
    lps = compute_lps(pattern)
    i = 0  # Index for text
    j = 0  # Index for pattern
    
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
            
        if j == m:
            # Pattern match found
            indices.append(i - j)
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            # Mismatch after j matches
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
                
    return indices


def rabin_karp_search(text: str, pattern: str, d: int = 256, q: int = 101) -> list:
    """
    Performs Rabin-Karp string matching using rolling hashes.
    Time Complexity: O(N + M) average, O(N * M) worst case (due to hash collisions).
    Space Complexity: O(1) auxiliary.
    
    Args:
        text (str): The document corpus to search in.
        pattern (str): The search pattern.
        d (int): Radix size (alphabet character set size, default 256).
        q (int): A prime number for modulo hashing (default 101, can use larger prime to minimize collisions).
        
    Returns:
        list: A list of starting indices where pattern matches text.
    """
    n = len(text)
    m = len(pattern)
    indices = []
    
    if m == 0 or n < m:
        return indices
        
    h = 1
    p = 0  # Hash value for pattern
    t = 0  # Hash value for text sliding window
    
    # Calculate h = (d^(m-1)) % q
    # Used to quickly subtract the leading digit hash value
    for i in range(m - 1):
        h = (h * d) % q
        
    # Calculate initial hash values for pattern and first window of text
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q
        
    # Slide the pattern over text
    for i in range(n - m + 1):
        # If hashes match, verify character-by-character to resolve collisions
        if p == t:
            match = True
            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break
            if match:
                indices.append(i)
                
        # Calculate hash value for next window of text:
        # Remove leading character, add trailing character
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            
            # Handle negative hash values (modulo in Python handles this, but explicit check is good practice)
            if t < 0:
                t = t + q
                
    return indices
