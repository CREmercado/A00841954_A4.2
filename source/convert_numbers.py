"""
Convert Numbers to Binary and Hexadecimal.

This program reads numbers from a file and converts them to binary and
hexadecimal representations. It handles both positive and negative numbers,
with negative numbers represented using two's complement notation.

Features:
    - Converts decimal numbers to binary (10-bit two's complement)
    - Converts decimal numbers to hexadecimal (40-bit two's complement)
    - Handles invalid data gracefully with #VALUE! markers
    - Displays results in console and saves to file
    - Tracks and reports execution time

Author: A00841954 Christian Erick Mercado Flores
Date: February 2026
"""

import sys
import time
from datetime import datetime


def decimal_to_binary(num):
    """
    Convert a decimal number to its binary representation.

    For positive numbers, uses the standard division-by-2 algorithm.
    For negative numbers, uses 10-bit two's complement representation.
    Zero is handled as a special case.

    Args:
        num (int): The decimal number to convert. Can be positive,
                   negative, or zero.

    Returns:
        str: Binary representation of the number.
             - Positive numbers: Standard binary (e.g., 100 -> "1100100")
             - Negative numbers: 10-bit two's complement
               (e.g., -5 -> "1111111011")
             - Zero: "0"

    Examples:
        >>> decimal_to_binary(100)
        '1100100'
        >>> decimal_to_binary(-5)
        '1111111011'
        >>> decimal_to_binary(0)
        '0'
    """
    # Special case: zero returns "0"
    if num == 0:
        return "0"

    # Negative numbers: use 10-bit two's complement
    # Formula: (2^10) + num gives the two's complement representation
    if num < 0:
        bits = 10
        # Shift left by 10 bits (equivalent to 2^10) and add negative num
        value = (1 << bits) + num
        # Format as binary with leading zeros to fill 10 bits
        return format(value, f'0{bits}b')

    # Positive numbers: use standard division-by-2 algorithm
    binary = ""
    while num > 0:
        # Get remainder (0 or 1) when dividing by 2
        remainder = num % 2
        # Prepend digit to build binary string right-to-left
        binary = str(remainder) + binary
        # Integer division by 2 for next iteration
        num = num // 2

    return binary


def decimal_to_hexadecimal(num):
    """
    Convert a decimal number to its hexadecimal representation.

    For positive numbers, uses the standard division-by-16 algorithm.
    For negative numbers, uses 40-bit two's complement representation.
    Zero is handled as a special case.

    Args:
        num (int): The decimal number to convert. Can be positive,
                   negative, or zero.

    Returns:
        str: Hexadecimal representation of the number in uppercase.
             - Positive numbers: Standard hex (e.g., 100 -> "64")
             - Negative numbers: 40-bit two's complement
               (e.g., -5 -> "FFFFFFFB")
             - Zero: "0"

    Examples:
        >>> decimal_to_hexadecimal(100)
        '64'
        >>> decimal_to_hexadecimal(-5)
        'FFFFFFFB'
        >>> decimal_to_hexadecimal(0)
        '0'
    """
    # Special case: zero returns "0"
    if num == 0:
        return "0"

    # Negative numbers: use 40-bit two's complement
    # Formula: (2^40) + num gives the two's complement representation
    if num < 0:
        bits = 40
        # Shift left by 40 bits (equivalent to 2^40) and add negative num
        value = (1 << bits) + num
        # Calculate width in hex digits (40 bits = 8 hex digits)
        width = bits // 4
        # Format as uppercase hexadecimal with leading zeros
        return format(value, f'0{width}X')

    # Positive numbers: use standard division-by-16 algorithm
    # Hexadecimal digits: 0-9 and A-F
    hex_chars = "0123456789ABCDEF"
    hexadecimal = ""

    while num > 0:
        # Get remainder when dividing by 16 (0-15)
        remainder = num % 16
        # Map remainder to hex character and prepend to result
        hexadecimal = hex_chars[remainder] + hexadecimal
        # Integer division by 16 for next iteration
        num = num // 16

    return hexadecimal


def read_numbers_from_file(filename):
    """
    Read numbers from a file and handle invalid data.

    Reads a file line by line, attempting to convert each line to an
    integer. Lines that cannot be converted are kept as strings for
    later processing. Empty lines are skipped.

    Args:
        filename (str): Path to the input file containing numbers.
                       Each number should be on a separate line.

    Returns:
        list: List containing integers for valid numbers and strings
              for invalid data. Empty if file is empty or has no data.

    Raises:
        SystemExit: If file is not found or permission is denied.

    Notes:
        - Decimal numbers are truncated to integers (10.7 -> 10)
        - Invalid strings are preserved in their original form
        - Line numbers are 1-indexed for user-friendly error messages
    """
    numbers = []

    try:
        # Open file with UTF-8 encoding for broad character support
        with open(filename, 'r', encoding='utf-8') as file:
            # Enumerate with start=1 for 1-indexed line numbers
            for line_number, line in enumerate(file, 1):
                # Remove leading/trailing whitespace
                line = line.strip()

                # Skip empty lines
                if not line:
                    continue

                try:
                    # First convert to float to handle decimals like "10.5"
                    number = float(line)
                    # Then truncate to integer
                    int_number = int(number)
                    numbers.append(int_number)

                except ValueError:
                    # If conversion fails, keep original string
                    # and warn user
                    print(
                        f"Warning: Invalid data on line {line_number}: "
                        f"'{line}' - Keeping as string"
                    )
                    numbers.append(line)

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    except PermissionError:
        print(f"Error: Permission denied to read file '{filename}'.")
        sys.exit(1)

    return numbers


def write_results_to_file(filename, conversions, elapsed_time, input_file):
    """
    Append conversion results to output file with timestamp.

    Creates a formatted report of number conversions and appends
    it to the output file. Each execution adds a new timestamped entry,
    allowing tracking of multiple runs.

    Args:
        filename (str): Path to output file (appended to)
        conversions (list): List of tuples containing:
                            (item_number, decimal, binary, hexadecimal)
        elapsed_time (float): Execution time in seconds
        input_file (str): Name of the input file that was processed

    File Format:
        - Header with timestamp and metadata
        - Table with conversion results
        - Execution time
        - Separator line between runs
    """

    try:
        # Open file in append mode to keep history
        with open(filename, "a", encoding="utf-8") as file:

            # Generate timestamp for this execution
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Write header section
            file.write("\n" + "=" * 70 + "\n")
            file.write("EXECUTION REPORT - NUMBER CONVERSIONS\n")
            file.write("=" * 70 + "\n")

            # Write metadata
            file.write(f"Timestamp: {timestamp}\n")
            file.write(f"Input File: {input_file}\n")
            file.write(f"Records Processed: {len(conversions)}\n")

            file.write("-" * 70 + "\n")

            # Write column headers
            file.write(
                f"{'ITEM':<8} {'Decimal':<15} "
                f"{'Binary':<25} {'Hexadecimal':<15}\n"
            )
            file.write("-" * 70 + "\n")

            # Write conversion rows
            for item, decimal, binary, hexadecimal in conversions:
                file.write(
                    f"{item:<8} {decimal:<15} "
                    f"{binary:<25} {hexadecimal:<15}\n"
                )

            # Write execution time
            file.write(f"\nElapsed Time: {elapsed_time:.6f} seconds\n")

            # Footer separator
            file.write("=" * 70 + "\n")

    except PermissionError:
        print(f"Error: Permission denied to write file '{filename}'.")


def print_results(conversions, elapsed_time):
    """
    Display conversion results to the console.

    Prints a formatted table with conversion results to standard output,
    matching the format used in the output file.

    Args:
        conversions (list): List of tuples, each containing:
                           (item_number, decimal, binary, hexadecimal)
        elapsed_time (float): Execution time in seconds.

    Notes:
        Output format mirrors the file output for consistency.
        Uses fixed-width columns for alignment.
    """
    # Print header section
    print("\n" + "=" * 70)
    print("NUMBER CONVERSION RESULTS")
    print("=" * 70)

    # Print column headers with fixed-width formatting
    print(
        f"{'ITEM':<8} {'Decimal':<15} {'Binary':<25} "
        f"{'Hexadecimal':<15}"
    )
    print("-" * 70)

    # Print each conversion result
    for item, decimal, binary, hexadecimal in conversions:
        print(
            f"{item:<8} {decimal:<15} {binary:<25} "
            f"{hexadecimal:<15}"
        )

    # Print footer with elapsed time
    print("\n" + "=" * 70)
    print(f"Elapsed Time: {elapsed_time:.6f} seconds")
    print("=" * 70 + "\n")


def main():
    """
    Execute the main program workflow.

    This function orchestrates the entire conversion process:
    1. Validates command-line arguments
    2. Reads numbers from input file
    3. Performs conversions for each number
    4. Displays results to console
    5. Saves results to output file

    Command-line usage:
        python convertNumbers.py <input_file>

    Returns:
        None

    Raises:
        SystemExit: If incorrect arguments, file not found, or no valid data.
    """
    # Validate command-line arguments
    # Expect exactly 2 arguments: script name and input filename
    if len(sys.argv) != 2:
        print("Usage: python convertNumbers.py fileWithData.txt")
        sys.exit(1)

    # Get input filename from command-line argument
    filename = sys.argv[1]

    # Record start time for performance measurement
    start_time = time.time()

    # Read and parse input file
    print(f"Reading data from '{filename}'...")
    numbers = read_numbers_from_file(filename)

    # Verify that file contains at least some data
    if not numbers:
        print("Error: No valid numbers found in the file.")
        sys.exit(1)

    # Count valid numeric entries vs invalid string entries
    valid_count = sum(1 for num in numbers if isinstance(num, int))
    print(
        f"Successfully read {len(numbers)} items "
        f"({valid_count} valid numbers)."
    )
    print("Converting numbers...")

    # Process each number and build conversions list
    conversions = []
    for index, num in enumerate(numbers, 1):
        # Check if entry is a string (invalid data)
        if isinstance(num, str):
            # For invalid data, show original string and #VALUE! markers
            conversions.append((index, num, '#VALUE!', '#VALUE!'))
        else:
            # For valid numbers, perform conversions
            binary = decimal_to_binary(num)
            hexadecimal = decimal_to_hexadecimal(num)
            conversions.append((index, num, binary, hexadecimal))

    # Record end time and calculate elapsed time
    end_time = time.time()
    elapsed_time = end_time - start_time

    # Display results to console
    print_results(conversions, elapsed_time)

    # Save results to output file
    output_filename = "results/ConvertionResults.txt"
    write_results_to_file(output_filename, conversions, elapsed_time, filename)

    # Confirm successful save
    print(f"Results saved to '{output_filename}'")


# Standard Python idiom to execute main() only when script is run directly
# (not when imported as a module)
if __name__ == "__main__":
    main()
