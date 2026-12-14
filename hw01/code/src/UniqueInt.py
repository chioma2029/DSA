#!/usr/bin/env python3

import os
import time
import tracemalloc


MIN_VALUE = -1023
MAX_VALUE = 1023
TOTAL_VALUES = 2047


class UniqueInt:
    """Process files and generate sorted unique integers."""

    def readNextItemFromFile(self, line):
        """Validate a line and return its integer or None."""

        line = line.rstrip("\r\n").strip(" \t")

        # Skip empty lines.
        if not line:
            return None

        index = 0
        sign = 1
        number = 0

        # Handle positive and negative signs.
        if line[0] == "-":
            sign = -1
            index = 1
        elif line[0] == "+":
            index = 1

        # Reject a sign without digits.
        if index == len(line):
            return None

        # Validate and convert each digit manually.
        while index < len(line):
            character = line[index]

            if character < "0" or character > "9":
                return None

            number = number * 10 + ord(character) - ord("0")

            # Reject numbers outside the allowed range.
            if number > MAX_VALUE:
                return None

            index += 1

        return number * sign

    def processFile(self, inputFilePath, outputFilePath):
        """Read, validate and write sorted unique integers."""

        # Use an integer as a compact bitset.
        seen = 0

        # Read the input file one line at a time.
        with open(inputFilePath, "r", encoding="utf-8") as inputFile:
            for line in inputFile:
                number = self.readNextItemFromFile(line)

                if number is not None:
                    position = number - MIN_VALUE

                    # Mark the integer as seen.
                    seen = seen | (1 << position)

        # Generate output in increasing order.
        with open(outputFilePath, "w") as outputFile:
            position = 0

            while position < TOTAL_VALUES:
                if seen & (1 << position):
                    number = position + MIN_VALUE
                    outputFile.write(str(number) + "\n")

                position += 1


def main():
    """Process every text file and measure performance."""

    input_directory = "sample_inputs"
    output_directory = "sample_results"

    os.makedirs(output_directory, exist_ok=True)

    processor = UniqueInt()

    # Process only text files.
    with os.scandir(input_directory) as files:
        for file in files:
            if not file.is_file() or not file.name.endswith(".txt"):
                continue

            input_path = os.path.join(
                input_directory, file.name
            )

            output_path = os.path.join(
                output_directory,
                file.name + "_results.txt"
            )

            # Measure execution time.
            start_time = time.perf_counter()

            processor.processFile(input_path, output_path)

            end_time = time.perf_counter()

            runtime = (end_time - start_time) * 1000

            # Measure peak Python memory in a separate run.
            tracemalloc.start()

            try:
                processor.processFile(input_path, output_path)
                current, peak = tracemalloc.get_traced_memory()
            finally:
                tracemalloc.stop()

            # Display performance measurements.
            print("----------------------------------------")
            print("File:", file.name)
            print("Runtime: {:.3f} ms".format(runtime))
            print("Memory usage:", peak, "Bytes")
            print("Output:", output_path)

    print("----------------------------------------")
    print("All input files processed successfully.")


if __name__ == "__main__":
    main()
