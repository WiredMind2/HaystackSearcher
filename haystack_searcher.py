import random
import string
import time
import math

def find_string_in_random(target, seed=None):
    """
    Generates a random sequence of characters until it finds the target string.
    """
    if seed is not None:
        random.seed(seed)
        print(f"Using fixed seed: {seed}")
    else:
        print("Using random seed")

    alphabet = string.ascii_lowercase + " "
    alphabet_size = len(alphabet)
    target_len = len(target)
    
    # Statistical expectations
    # Probability of target appearing in any given window of length target_len is (1/N)^L
    # The expected number of trials (windows) to see the target is N^L
    expected_iterations = alphabet_size ** target_len
    prob_per_char = 1 / expected_iterations
    
    print("-" * 30)
    print(f"TARGET:          '{target}'")
    print(f"ALPHABET SIZE:   {alphabet_size}")
    print(f"EXPECTED ATTS:   {expected_iterations:,}")
    print(f"PROBABILITY:     {prob_per_char:.10e}")
    print("-" * 30)
    
    current_attempt = ""
    attempts = 0
    start_time = time.time()
    
    while current_attempt != target:
        # Generate a random character
        char = random.choice(alphabet)
        
        # Maintain a sliding window of the same length as the target
        if len(current_attempt) < target_len:
            current_attempt += char
        else:
            current_attempt = current_attempt[1:] + char
            
        attempts += 1
        
        # Progress logging every 1,000,000 characters
        if attempts % 1000000 == 0:
            now = time.time()
            elapsed = now - start_time
            speed = attempts / elapsed
            remaining_expected = max(0, expected_iterations - attempts)
            est_remaining_time = remaining_expected / speed if speed > 0 else 0
            
            print(f"[{time.strftime('%H:%M:%S')}] Attempts: {attempts:,} | "
                  f"Speed: {speed/1000:.1f}k chars/sec | "
                  f"Est. remaining: {est_remaining_time:.1f}s")

    end_time = time.time()
    duration = end_time - start_time
    
    print("-" * 30)
    print(f"SUCCESS!")
    print(f"Found '{target}' in {attempts:,} attempts.")
    print(f"Total time: {duration:.4f} seconds.")
    print(f"Average speed: {attempts/duration:,.2f} attempts/sec")
    expected_time = expected_iterations / (attempts/duration)
    print(f"Expected time was: {expected_time:.2f} seconds.")
    print("-" * 30)

if __name__ == "__main__":
    # Settings
    TARGET_STRING = "william"
    RANDOM_SEED = 42  # Set to None for truly random execution
    
    find_string_in_random(TARGET_STRING, seed=RANDOM_SEED)
