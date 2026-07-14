import re

class PipelineStep:
    def process(self, data):
        pass

class DataLoader(PipelineStep):
    def process(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                lines = [line.strip() for line in f]
            print(f"Loaded {len(lines)} lines from '{filename}'")
            return lines
        except:
            print(f"Error: Could not read '{filename}'")
            return []

class TextCleaner(PipelineStep):
    def __init__(self):
        self.pattern = re.compile(r'[^\w\s]')
    
    def process(self, lines):
        cleaned = []
        for line in lines:
            line = line.lower()
            line = self.pattern.sub('', line)
            line = ' '.join(line.split())
            cleaned.append(line)
        print(f"Cleaned {len(lines)} lines")
        return cleaned

class TextAnalyzer(PipelineStep):
    def process(self, lines):
        if not lines:
            return {"lines": 0, "avg": 0.0, "unique": 0}
        
        all_words = []
        for line in lines:
            all_words.extend(line.split())
        
        lines_count = len(lines)
        words_count = len(all_words)
        
        avg_words = words_count / lines_count if lines_count > 0 else 0
        unique_words = len(set(all_words))
        
        print(f"Analysis: {lines_count} lines, {words_count} words")
        
        return {
            "lines": lines_count,
            "avg": round(avg_words, 2),
            "unique": unique_words
        }

class ReportGenerator:
    def print_to_console(self, stats):
        print("\n" + "=" * 40)
        print("TEXT ANALYSIS REPORT")
        print("=" * 40)
        print(f"Total lines: {stats.get('lines', 0)}")
        print(f"Avg words per line: {stats.get('avg', 0)}")
        print(f"Unique words: {stats.get('unique', 0)}")
        print("=" * 40)
    
    def save_to_file(self, stats, filename):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("TEXT ANALYSIS RESULTS\n")
                f.write("=" * 30 + "\n\n")
                f.write(f"Total lines: {stats.get('lines', 0)}\n")
                f.write(f"Average words per line: {stats.get('avg', 0)}\n")
                f.write(f"Unique words: {stats.get('unique', 0)}\n")
            print(f"Saved report to '{filename}'")
        except:
            print(f"Error saving to '{filename}'")

class AIPipeline:
    def __init__(self, *steps):
        self.steps = steps
    
    def run(self, input_data):
        print("Starting pipeline...")
        current = input_data
        
        for i, step in enumerate(self.steps, 1):
            print(f"\nStep {i}: {step.__class__.__name__}")
            current = step.process(current)
            if not current:
                return None
        
        print("\nPipeline completed successfully!")
        return current