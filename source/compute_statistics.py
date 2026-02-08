"""
Compute Descriptive Statistics from File.

This program reads numbers from a file and computes descriptive statistics
including mean, median, mode, standard deviation and variance.
All calculations are implemented from scratch without using statistics
libraries.

Features:
    - Reads and validates data from a text file, handling invalid entries
    - Computes mean, median, mode, variance (sample), and standard deviation
    - Formats output to 15 significant digits, replacing excess with zeros
    - Displays results in console and saves to an output file with timestamp
    - Mode displays as "#N/A" if no mode exists, or lists multiple modes if they exist

Author: A00841954 Christian Erick Mercado Flores
Date: February 2026
"""

import sys
import time
from datetime import datetime


def _process_integer_part(integer, digits_seen):
    """
    Process the integer part of a number for 15-digit precision.

    Keeps only the first 15 significant digits, replacing subsequent
    digits with zeros.

    Args:
        integer (str): Integer part of the number as string
        digits_seen (int): Count of significant digits already processed

    Returns:
        tuple: (processed integer string, updated digit count)
    """
    result = ""

    for char in integer:
        if char.isdigit():
            # Keep digit if within 15-digit limit, otherwise use zero
            result += char if digits_seen < 15 else "0"

            # Count significant digits (skip leading zeros)
            if char != "0" or digits_seen > 0:
                digits_seen += 1
        else:
            # Preserve non-digit characters (e.g., decimal point)
            result += char

    return result, digits_seen


def _process_decimal_part(decimal, digits_seen):
    """
    Process the decimal part of a number for 15-digit precision.

    Keeps only digits that fit within the 15-digit significant figure
    limit, replacing the rest with zeros.

    Args:
        decimal (str): Decimal part of the number as string
        digits_seen (int): Count of significant digits already processed

    Returns:
        str: Processed decimal string with appropriate zeros
    """
    result = ""

    for char in decimal:
        # Keep digit if within limit, otherwise replace with zero
        result += char if digits_seen < 15 else "0"

        # Count significant digits in decimal part
        if char.isdigit() and (char != "0" or digits_seen > 0):
            digits_seen += 1

    return result


def format_output_15(num):
    """
    Format number to display only first 15 significant digits.

    This function limits numerical output to 15 significant figures
    to maintain consistency and prevent floating-point precision issues.
    Everything after the 15th significant digit is replaced with zeros.

    Args:
        num (float or str): Number to format, or string to pass through

    Returns:
        str: Formatted string with exactly 6 decimal places

    Examples:
        >>> format_output_15(123.456789012345678)
        '123.456789'
        >>> format_output_15(0)
        '0.000000'
    """
    # Pass through strings unchanged
    if isinstance(num, str):
        return num

    # Handle zero specially
    if num == 0:
        return "0.000000"

    # Convert to high-precision string
    string_num = f"{num:.30f}"

    # Extract and preserve sign
    sign = ""
    if string_num.startswith("-"):
        sign = "-"
        string_num = string_num[1:]

    # Split into integer and decimal parts
    integer, decimal = string_num.split(".")

    # Process both parts with 15-digit limit
    digits_seen = 0
    result_integer, digits_seen = _process_integer_part(integer, digits_seen)
    result_decimal = _process_decimal_part(decimal, digits_seen)

    # Reconstruct the number
    final_number = f"{sign}{result_integer}.{result_decimal}"

    # Format to exactly 6 decimal places
    integer_part, decimal_part = final_number.split(".")
    decimal_part = decimal_part[:6].ljust(6, "0")

    return f"{integer_part}.{decimal_part}"


def read_numbers_from_file(filename):
    """
    Read and validate numbers from a text file.

    Reads a file line by line, attempting to convert each line to a float.
    Handles invalid data by attempting to clean it (removing letters) or
    skipping it entirely. Tracks both valid numbers and total record count.

    Args:
        filename (str): Path to the input file containing numbers

    Returns:
        tuple: (list of valid floats, total record count including invalid)

    Raises:
        SystemExit: If file is not found or permission is denied

    Examples:
        Valid line: "123.45" -> 123.45
        Invalid line with letters: "123abc" -> 123.0 (with warning)
        Invalid line: "abc" -> skipped (with warning)
    """
    numbers = []
    total_records = 0

    try:
        with open(filename, "r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, 1):

                # Remove leading/trailing whitespace
                line = line.strip()

                # Count every record including empty lines
                total_records += 1

                # Skip empty lines
                if not line:
                    continue

                # Try to convert line to float
                try:
                    number = float(line)
                    numbers.append(number)

                except ValueError:
                    # Attempt to clean data by removing alphabetic chars
                    cleaned_line = "".join(
                        char for char in line if not char.isalpha()
                    )

                    try:
                        number = float(cleaned_line)

                        # Warn user about data cleaning
                        print(
                            f"Warning: Cleaned data on line {line_number}: "
                            f"'{line}' -> '{cleaned_line}'"
                        )

                        numbers.append(number)

                    except ValueError:
                        # Data is invalid even after cleaning
                        print(
                            f"Warning: Invalid data on line {line_number}: "
                            f"'{line}' - Skipping"
                        )

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    except PermissionError:
        print(f"Error: Permission denied to read file '{filename}'.")
        sys.exit(1)

    return numbers, total_records


def calculate_mean(numbers):
    """
    Calculate the arithmetic mean (average) of a list of numbers.

    The mean is calculated as the sum of all values divided by the
    count of values.

    Args:
        numbers (list): List of numeric values

    Returns:
        float: Arithmetic mean, or 0.0 if list is empty

    Formula:
        mean = (sum of all values) / (count of values)
    """
    if not numbers:
        return 0.0

    # Calculate mean using basic arithmetic operations
    total = sum(numbers)
    return total / len(numbers)


def calculate_median(numbers):
    """
    Calculate the median (middle value) of a list of numbers.

    The median is the middle value when numbers are sorted. For an even
    count of numbers, it's the average of the two middle values.
    Uses bubble sort algorithm implemented from scratch.

    Args:
        numbers (list): List of numeric values

    Returns:
        float: Median value, or 0.0 if list is empty

    Algorithm:
        1. Sort numbers using bubble sort (O(n^2))
        2. If odd count: return middle element
        3. If even count: return average of two middle elements
    """
    if not numbers:
        return 0.0

    # Create a copy to avoid modifying original list
    sorted_numbers = numbers.copy()
    numbers_size = len(sorted_numbers)

    # Bubble sort implementation
    for i in range(numbers_size):
        for j in range(0, numbers_size - i - 1):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                # Swap adjacent elements if they're in wrong order
                sorted_numbers[j], sorted_numbers[j + 1] = (
                    sorted_numbers[j + 1],
                    sorted_numbers[j],
                )

    # Calculate median based on count parity
    if numbers_size % 2 == 0:
        # Even count: average of two middle values
        median = (sorted_numbers[numbers_size // 2 - 1] + sorted_numbers[numbers_size // 2]) / 2
    else:
        # Odd count: single middle value
        median = sorted_numbers[numbers_size // 2]

    return median


def calculate_mode(numbers):
    """
    Calculate the mode (most frequent value) of a list of numbers.

    The mode is the value that appears most frequently. If all values
    appear with the same frequency, there is no mode (returns None).
    If multiple modes exist, returns all modes found.

    Args:
        numbers (list): List of numeric values

    Returns:
        float, list, or None: Mode value(s) or None if no mode exists

    Notes:
        - Returns None (displays as #N/A) when all values are unique
        - Returns list of modes if multiple values share the highest frequency
        - Uses dictionary-based frequency counting (O(n) complexity)
    """
    if not numbers:
        return None

    # Count frequency of each number using dictionary
    frequency = {}

    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    # Find the maximum frequency
    max_frequency = max(frequency.values())

    # If all values appear only once, there is no mode
    if max_frequency == 1:
        return None

    # Return all numbers that have the maximum frequency (handle multiple
    # modes)
    modes = [num for num, freq in frequency.items() if freq == max_frequency]
    if len(modes) == 1:
        return modes[0]

    return modes


def calculate_variance(numbers, sample=False):
    """
    Calculate the variance of a list of numbers.

    Variance measures how spread out the numbers are from their mean.
    Can calculate either population variance (n) or sample variance (n-1).

    Args:
        numbers (list): List of numeric values
        sample (bool): If True, use sample variance (n-1);
                      if False, use population variance (n)

    Returns:
        float: Variance value, or 0.0 if list is empty

    Formulas:
        Population variance: var_pop = sum((xi - mean)**2) / n
        Sample variance: var_sam = sum((xi - mean)**2) / (n - 1)

    Notes:
        - Sample variance (n-1) corrects for bias in estimation
        - Population variance (n) assumes complete population data
    """
    if not numbers:
        return 0.0

    # Sample variance undefined for single value
    if len(numbers) == 1 and sample:
        return 0.0

    # Calculate mean first
    mean = calculate_mean(numbers)

    # Sum of squared differences from mean
    sum_squared_diff = sum((num - mean) ** 2 for num in numbers)

    # Choose divisor based on variance type
    divisor = len(numbers) - 1 if sample else len(numbers)

    return sum_squared_diff / divisor


def calculate_standard_deviation(numbers):
    """
    Calculate the standard deviation of a list of numbers.

    Standard deviation is the square root of variance and measures
    the average distance of values from the mean. Uses Newton's method
    to calculate square root without math library.

    Args:
        numbers (list): List of numeric values

    Returns:
        float: Standard deviation value, or 0.0 if variance is zero

    Algorithm:
        1. Calculate population variance
        2. Compute square root using Newton's method (iterative)
        3. Tolerance: 0.00001 for convergence

    Formula:
        std_dev = sqrt(variance) where variance is population variance
    """
    # Use population variance for standard deviation
    variance = calculate_variance(numbers, sample=False)

    # Standard deviation of zero variance is zero
    if variance == 0:
        return 0

    # Newton's method for square root calculation
    # Initial guess
    std_dev = variance
    tolerance = 0.00001

    # Iterate until convergence
    while True:
        # Newton's formula: x_new = (x + n/x) / 2
        root = 0.5 * (std_dev + variance / std_dev)

        # Check for convergence
        if abs(root - std_dev) < tolerance:
            break

        std_dev = root

    return root


def write_results_to_file(filename, results, elapsed_time, input_file):
    """
    Append statistical results to output file with timestamp.

    Creates a formatted report of the statistical analysis and appends
    it to the output file. Each execution adds a new timestamped entry,
    allowing tracking of multiple analyses.

    Args:
        filename (str): Path to output file (appended to)
        results (dict): Dictionary containing all statistical results
        elapsed_time (float): Time taken for computation in seconds
        input_file (str): Name of the input file that was processed

    Dictionary Keys Expected:
        - count: Total number of records processed
        - mean: Arithmetic mean
        - median: Median value
        - mode: Mode values or None
        - variance: Variance value
        - std_dev: Standard deviation value

    File Format:
        - Header with timestamp and metadata
        - Statistical results with 15-digit precision
        - Execution time
        - Separator line between runs
    """
    try:
        # Open file in append mode to keep history
        with open(filename, "a", encoding="utf-8") as file:

            # Generate timestamp for this execution
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Write header section
            file.write("\n" + "=" * 60 + "\n")
            file.write("EXECUTION REPORT\n")
            file.write("=" * 60 + "\n")

            # Write metadata
            file.write(f"Timestamp: {timestamp}\n")
            file.write(f"Input File: {input_file}\n")
            file.write(f"Records Processed: {results['count']:.0f}\n")

            file.write("-" * 60 + "\n")

            # Write statistical results with formatting
            file.write(f"Count: {results['count']:.0f}\n")
            file.write(f"Mean: {format_output_15(results['mean'])}\n")
            file.write(f"Median: {format_output_15(results['median'])}\n")

            # Handle mode specially (may be None or list of modes)
            mode_output = (
                "#N/A"
                if results["mode"] is None
                else (
                    ", ".join(format_output_15(m) for m in results["mode"])
                    if isinstance(results["mode"], list)
                    else format_output_15(results["mode"])
                )
            )

            file.write(f"Mode: {mode_output}\n")

            file.write(
                f"Standard Deviation: "
                f"{format_output_15(results['std_dev'])}\n"
            )

            file.write(
                f"Variance: {format_output_15(results['variance'])}\n"
            )

            # Write execution time
            file.write(f"\nElapsed Time: {elapsed_time:.6f} seconds\n")

            # Write footer separator
            file.write("=" * 60 + "\n")

    except PermissionError:
        print(f"Error: Permission denied to write file '{filename}'.")


def print_results(results, elapsed_time):
    """
    Display statistical results to console in formatted output.

    Prints all calculated statistics in a readable format with
    proper alignment and separators.

    Args:
        results (dict): Dictionary containing all statistical results
        elapsed_time (float): Time taken for computation in seconds

    Dictionary Keys Expected:
        - count: Total number of records processed
        - mean: Arithmetic mean
        - median: Median value
        - mode: Mode values or None
        - variance: Variance value
        - std_dev: Standard deviation value

    Output Format:
        - Header with title
        - Each statistic on its own line
        - Mode displays as "#N/A" if no mode exists
        - Elapsed time at the end
        - Footer separator
    """
    # Print header
    print("\n" + "=" * 50)
    print("DESCRIPTIVE STATISTICS RESULTS")
    print("=" * 50)

    # Print count (total records including invalid)
    print(f"Count: {results['count']:.0f}")

    # Print formatted statistics
    print(f"Mean: {format_output_15(results['mean'])}")
    print(f"Median: {format_output_15(results['median'])}")

    # Handle mode specially (displays #N/A if None)
    mode_output = (
        "#N/A"
        if results["mode"] is None
        else (
            ", ".join(format_output_15(m) for m in results["mode"])
            if isinstance(results["mode"], list)
            else format_output_15(results["mode"])
        )
    )
    print(f"Mode: {mode_output}")

    # Print variance measures
    print(f"Standard Deviation: {format_output_15(results['std_dev'])}")
    print(f"Variance: {format_output_15(results['variance'])}")

    # Print execution time
    print(f"\nElapsed Time: {elapsed_time:.6f} seconds")

    # Print footer
    print("=" * 50 + "\n")


def main():
    """
    Main program execution function.

    Orchestrates the complete workflow:
    1. Validates command-line arguments
    2. Reads and validates data from input file
    3. Computes all descriptive statistics
    4. Displays results to console
    5. Saves results to output file

    Command-line Usage:
        python computeStatistics.py <input_file>

    Statistics Computed:
        - Count (total records)
        - Mean (average)
        - Median (middle value)
        - Mode (most frequent value)
        - Variance (sample variance, n-1)
        - Standard Deviation (population std dev, n)
    """
    # Validate command-line arguments
    if len(sys.argv) != 2:
        print("Usage: python compute_statistics.py fileWithData.txt")
        sys.exit(1)

    filename = sys.argv[1]

    # Start timing the execution
    start_time = time.time()

    # Read and validate input data
    print(f"Reading data from '{filename}'...")
    numbers, total_records = read_numbers_from_file(filename)

    # Ensure we have valid data to process
    if not numbers:
        print("Error: No valid numbers found in the file.")
        sys.exit(1)

    print(f"Successfully read {len(numbers)} valid numbers.")

    # Compute all descriptive statistics
    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    mode = calculate_mode(numbers)
    variance = calculate_variance(numbers, sample=True)
    std_dev = calculate_standard_deviation(numbers)

    # End timing
    end_time = time.time()
    elapsed_time = end_time - start_time

    # Package results in dictionary
    results = {
        "count": total_records,  # Total records (including invalid)
        "mean": mean,
        "median": median,
        "mode": mode,
        "variance": variance,
        "std_dev": std_dev,
    }

    # Display results to user
    print_results(results, elapsed_time)

    # Save results to file
    output_filename = "results/StatisticsResults.txt"
    write_results_to_file(output_filename, results, elapsed_time, filename)

    print(f"Results saved to '{output_filename}'")


# Program entry point
if __name__ == "__main__":
    main()
