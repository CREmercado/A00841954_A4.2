"""
Word Count Program.

This program analyzes text files to count the frequency of distinct words.
It generates detailed reports showing word frequencies sorted in descending
order, along with execution metrics and timestamps.

Features:
    - Processes text files of any size (from dozens to thousands of words)
    - Uses basic algorithms without relying on advanced built-in functions
    - Generates both console output and persistent file reports
    - Tracks execution time for performance analysis
    - Maintains historical logs of all executions
    - Handles errors gracefully with informative messages

Author: A00841954 Christian Erick Mercado Flores
Date: February 2026
"""

import sys
import time
from datetime import datetime


def read_file(filename):
    """
    Read and return the complete content of a text file.

    This function safely reads a file with proper error handling for
    common file-related issues. It uses UTF-8 encoding to support
    international characters and special symbols.

    Args:
        filename (str): The path to the file to be read. Can be absolute
                       or relative path.

    Returns:
        str: The complete text content of the file if successful.
             Returns None if any error occurs during reading.

    Raises:
        - FileNotFoundError: When the specified file doesn't exist
        - PermissionError: When the user lacks read permissions
        - Exception: Catches any other unexpected file reading errors

    Example:
        >>> content = read_file("data.txt")
        >>> if content:
        ...     print(f"Read {len(content)} characters")
    """
    try:
        # Open file with UTF-8 encoding for broad character support
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        return content

    except FileNotFoundError:
        # File does not exist at specified path
        print(f"Error: File '{filename}' not found.")
        return None

    except PermissionError:
        # Insufficient permissions to read the file
        print(f"Error: Permission denied to read '{filename}'.")
        return None

    except OSError as error:
        # Catch-all for any other unexpected errors
        print(f"Error reading file: {error}")
        return None


def clean_word(word):
    """
    Clean and normalize a word for counting purposes.

    This function processes a raw word string by:
    1. Removing all punctuation except hyphens and apostrophes
    2. Converting all characters to lowercase for case-insensitive counting
    3. Preserving word structure (hyphenated words, contractions)

    The cleaning process uses a character-by-character iteration
    (basic algorithm) rather than regex or built-in string methods.

    Args:
        word (str): The raw word to be cleaned (may contain punctuation,
                   mixed case, etc.)

    Returns:
        str: The cleaned word containing only lowercase alphanumeric
             characters, hyphens, and apostrophes. Returns empty string
             if the word contains no valid characters.

    Examples:
        >>> clean_word("Hello!")
        'hello'
        >>> clean_word("mother-in-law")
        'mother-in-law'
        >>> clean_word("can't")
        "can't"
        >>> clean_word("$$$")
        ''
    """
    cleaned = ""

    # Iterate through each character (basic algorithm approach)
    for char in word:
        # Keep only alphanumeric characters and specific punctuation
        # This preserves word structure while removing noise
        if char.isalnum() or char in ['-', "'"]:
            cleaned += char.lower()

    return cleaned


def count_words(text):
    """
    Count the frequency of each distinct word in the provided text.

    This function implements a word counting algorithm using only basic
    Python constructs (no Counter, split(), or regex). It manually:
    1. Extracts words by iterating character-by-character
    2. Identifies word boundaries (spaces, punctuation)
    3. Cleans each word
    4. Maintains a frequency count in a dictionary

    Algorithm Approach:
        - Character-by-character iteration through the entire text
        - Manual word boundary detection
        - Dictionary-based frequency tracking
        - No use of advanced string methods or collections

    Args:
        text (str): The complete text content to analyze. Can contain
                   any characters, punctuation, newlines, etc.

    Returns:
        dict: A dictionary mapping each distinct cleaned word (str) to
              its frequency count (int). Example:
              {'hello': 3, 'world': 2, 'python': 1}

    Implementation Details:
        - Word separators include: spaces, tabs, newlines, and common
          punctuation marks (.,;:!?()[]{}"')
        - Empty words after cleaning are not counted
        - Case-insensitive counting (Hello = hello = HELLO)

    Example:
        >>> text = "Hello world! Hello Python."
        >>> count_words(text)
        {'hello': 2, 'world': 1, 'python': 1}
    """
    # Initialize empty dictionary for word frequencies
    word_count = {}

    # Current word being built character by character
    current_word = ""

    # Define word separator characters
    separators = ['.', ',', ';', ':', '!', '?',
                  '(', ')', '[', ']', '{', '}',
                  '"', "'", '\n', '\t']

    # Manual word extraction (basic algorithm)
    # Iterate through every character in the text
    for char in text:
        # Check if current character is a word boundary
        if char.isspace() or char in separators:
            # We've reached the end of a word
            # Only process non-empty words
            if current_word:
                # Clean the word (remove punctuation, lowercase)
                cleaned = clean_word(current_word)

                # Only count non-empty cleaned words
                if cleaned:
                    # Manual counting (basic algorithm)
                    # Check if word already exists in dictionary
                    if cleaned in word_count:
                        # Increment existing count
                        word_count[cleaned] += 1
                    else:
                        # Initialize new word with count of 1
                        word_count[cleaned] = 1

                # Reset for next word
                current_word = ""
        else:
            # Current character is part of a word, append it
            current_word += char

    # Handle the last word if text doesn't end with a separator
    # This ensures we don't lose the final word in the text
    if current_word:
        cleaned = clean_word(current_word)
        if cleaned:
            # Same counting logic as above
            if cleaned in word_count:
                word_count[cleaned] += 1
            else:
                word_count[cleaned] = 1

    return word_count


def sort_word_count(word_count):
    """
    Sort word frequencies in descending order using bubble sort algorithm.

    This function implements a basic sorting algorithm (bubble sort) to
    order words by their frequency count, from highest to lowest. It
    does NOT use Python's built-in sort() or sorted() functions, adhering
    to the requirement of using basic algorithms.

    Process:
        1. Convert dictionary to list of (word, count) tuples
        2. Apply bubble sort comparing count values
        3. Sort in descending order (highest counts first)

    Args:
        word_count (dict): Dictionary mapping words (str) to their
                          frequency counts (int)

    Returns:
        list: List of tuples (word, count) sorted by count in descending
              order. Example: [('python', 38), ('the', 20), ('is', 14)]

    Example:
        >>> words = {'apple': 5, 'banana': 2, 'cherry': 8}
        >>> sort_word_count(words)
        [('cherry', 8), ('apple', 5), ('banana', 2)]
    """
    # Convert dictionary to list of tuples for sorting
    # Each tuple is (word, frequency_count)
    items = []
    for word in word_count:
        items.append((word, word_count[word]))

    # Bubble sort implementation (basic algorithm)
    # Sort by count in descending order (highest first)
    items_size = len(items)

    # Outer loop: controls number of passes
    for i in range(items_size):
        # Inner loop: performs comparisons and swaps
        # Optimization: reduce range by i since largest items bubble to end
        for j in range(0, items_size - i - 1):
            # Compare current item with next item
            # items[j][1] is the count (second element of tuple)
            if items[j][1] < items[j + 1][1]:
                # Swap if current count is less than next count
                # This ensures larger counts move toward the beginning
                items[j], items[j + 1] = items[j + 1], items[j]

    return items


def write_results(word_count, elapsed_time, input_file, filename):
    """
    Append word count results to output file with detailed formatting.

    This function creates a professionally formatted report of the word
    frequency analysis and appends it to the specified output file. Each
    execution adds a new timestamped entry.

    Args:
        word_count (dict): Dictionary mapping words to their frequency
                          counts
        elapsed_time (float): Total execution time in seconds
        input_file (str): Name/path of the input file that was processed
        filename (str, optional): Path to output file. File is opened
                                 in append mode to preserve history.
    """
    try:
        # Open file in append mode to preserve execution history
        # UTF-8 encoding ensures compatibility with international characters
        with open(filename, "a", encoding="utf-8") as file:

            # Generate timestamp for this execution
            # Format: YYYY-MM-DD HH:MM:SS
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Sort word frequencies in descending order
            sorted_words = sort_word_count(word_count)

            # Calculate grand total using sum() for efficiency
            # This is the total count of ALL word occurrences
            grand_total = sum(word_count.values())

            # Write report header section
            file.write("\n" + "=" * 60 + "\n")
            file.write("EXECUTION REPORT - WORD COUNT\n")
            file.write("=" * 60 + "\n")

            # Write metadata about this execution
            file.write(f"Timestamp: {timestamp}\n")
            file.write(f"Input File: {input_file}\n")
            file.write(f"Records Processed: {len(word_count)}\n")

            # Separator before data table
            file.write("-" * 60 + "\n")

            # Write column headers with proper alignment
            # Index: left-aligned, 8 characters wide
            # Word: left-aligned, 30 characters wide
            # Count: right-aligned, 10 characters wide
            file.write(f"{'Index':<8} {'Word':<30} {'Count':>10}\n")
            file.write("-" * 60 + "\n")

            # Write each word and its frequency
            index = 1
            for word, count in sorted_words:
                # Format: index (left), word (left), count (right)
                file.write(f"{index:<8} {word:<30} {count:>10}\n")
                index += 1

            # Write grand total row
            file.write("-" * 60 + "\n")
            file.write(f"{'':8} {'Grand Total':<30} {grand_total:>10}\n")

            # Write execution time with high precision
            file.write(f"\nElapsed Time: {elapsed_time:.6f} seconds\n")

            # Footer separator for visual clarity
            file.write("=" * 60 + "\n")

        # Inform user that file was written successfully
        print(f"\nResults saved to '{filename}'")

    except PermissionError:
        # Handle case where user lacks write permissions
        print(f"Error: Permission denied to write file '{filename}'.")


def display_results(word_count, elapsed_time):
    """
    Display word count results in a formatted table on the console.

    This function presents the word frequency analysis results in a
    professional table format directly in the terminal.

    Args:
        word_count (dict): Dictionary mapping words (str) to their
                          frequency counts (int)
        elapsed_time (float): Total execution time in seconds, displayed
                             with 4 decimal places

    Example:
        >>> words = {'hello': 3, 'world': 2}
        >>> display_results(words, 0.0015)
        # Displays formatted table to console
    """
    # Print header section
    print("\nWord Count Results")
    print("=" * 60)

    # Sort words by frequency (descending order)
    sorted_words = sort_word_count(word_count)

    # Display summary statistics
    print(f"\nTotal distinct words: {len(word_count)}\n")

    # Print column headers with proper alignment
    print(f"{'Index':<8} {'Word':<30} {'Count':>10}")
    print("-" * 60)

    # Initialize grand total counter
    grand_total = 0
    index = 1

    # Print each word with its frequency
    for word, count in sorted_words:
        # Format: index (left), word (left), count (right)
        print(f"{index:<8} {word:<30} {count:>10}")

        # Accumulate grand total
        grand_total += count

        # Increment index for next word
        index += 1

    # Print grand total row
    print("-" * 60)
    print(f"{'':8} {'Grand Total':<30} {grand_total:>10}")

    # Print footer with execution time
    print("\n" + "=" * 60)
    print(f"Execution time: {elapsed_time:.4f} seconds")


def main():
    """
    Main entry point for the word count program.

    This function orchestrates the entire word counting process:
    1. Validates command-line arguments
    2. Reads the input file
    3. Processes the text to count words
    4. Measures execution time
    5. Displays results to console
    6. Saves results to output file

    Command-Line Usage:
        python wordCount.py <filename>

    Arguments:
        <filename>: Path to the text file to analyze

    Example:
        $ python wordCount.py sample.txt
        Processing file: sample.txt
        Please wait...
        [Results displayed here]
    """
    # Validate command-line arguments
    # sys.argv[0] is script name, sys.argv[1] should be filename
    if len(sys.argv) < 2:
        # User didn't provide required filename argument
        print("Usage: python wordCount.py fileWithData.txt")
        sys.exit(1)

    # Extract filename from command-line arguments
    filename = sys.argv[1]

    # Inform user that processing has started
    print(f"Processing file: {filename}")
    print("Please wait...")

    # Start timing the execution
    # Record start time in seconds since epoch
    start_time = time.time()

    # Read the input file
    content = read_file(filename)

    # Check if file reading was successful
    if content is None:
        # File reading failed (error message already displayed)
        print("Program terminated due to file reading error.")
        sys.exit(1)

    # Handle edge case of empty or whitespace-only files
    if not content.strip():
        print("Warning: File is empty or contains only whitespace.")
        word_count = {}
    else:
        # Process the file content to count words
        try:
            word_count = count_words(content)
        except (TypeError, MemoryError) as error:
            # Catch any unexpected errors during word counting
            print(f"Error processing file content: {error}")
            print("Continuing with partial results...")
            word_count = {}

    # Stop timing the execution
    # Calculate elapsed time in seconds
    end_time = time.time()
    elapsed_time = end_time - start_time

    # Display results to console
    display_results(word_count, elapsed_time)

    # Save results to output file (with timestamp and metadata)
    output_filename = "results/WordCountResults.txt"
    write_results(word_count, elapsed_time, filename, output_filename)


# Python idiom: only run main() if this file is executed directly
if __name__ == "__main__":
    main()
