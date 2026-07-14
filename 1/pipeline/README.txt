================================================================================
TEXT PROCESSING PIPELINE
================================================================================

A modular text processing pipeline built with Object-Oriented Programming.
Processes text files by loading, cleaning, and analyzing content.

================================================================================
TECHNOLOGIES
================================================================================

- Python 3.x
- Regular Expressions (re)

================================================================================
PROJECT STRUCTURE
================================================================================

pipeline.py      - Core pipeline classes
main.py          - Entry point and orchestration
sample_data.txt  - Sample input text file
output.txt       - Sample output report

================================================================================
CLASSES
================================================================================

1) PipelineStep
   - Base class for all pipeline steps

2) DataLoader
   - Loads text from a file
   - Returns list of lines

3) TextCleaner
   - Converts text to lowercase
   - Removes punctuation
   - Removes extra whitespace

4) TextAnalyzer
   - Counts total lines
   - Calculates average words per line
   - Counts unique words

5) ReportGenerator
   - Prints report to console
   - Saves report to file

6) AIPipeline
   - Orchestrates the pipeline steps
   - Manages data flow

================================================================================
HOW TO RUN
================================================================================

python main.py

# Output will show:
# - Total lines
# - Average words per line
# - Unique words count

================================================================================
SAMPLE OUTPUT
================================================================================

TEXT ANALYSIS REPORT
========================================
Total lines: 29
Avg words per line: 6.1
Unique words: 119
========================================

================================================================================
KEY FEATURES
================================================================================

- Object-Oriented Design
- Modular and reusable components
- Separation of concerns
- Error handling
- Console and file output support

================================================================================
AUTHOR
================================================================================

Parham Quantum

================================================================================