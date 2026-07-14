from pipeline import DataLoader, TextCleaner, TextAnalyzer, ReportGenerator, AIPipeline

def main():
    print("TEXT PROCESSING PIPELINE")
    print("-" * 30)
    
    # Setup components
    loader = DataLoader()
    cleaner = TextCleaner()
    analyzer = TextAnalyzer()
    reporter = ReportGenerator()
    
    # Create pipeline
    pipeline = AIPipeline(loader, cleaner, analyzer)
    
    # Run pipeline
    filename = './sample_data.txt'
    if not filename:
        filename = "sample.txt"
    
    results = pipeline.run(filename)
    
    # Show results
    if results:
        reporter.print_to_console(results)
        
        save = input("\nSave results to file? (y/n): ").lower()
        if save == 'y':
            output_file = './output.txt'
            if not output_file:
                output_file = "report.txt"
            reporter.save_to_file(results, output_file)
    
    print("\nProgram finished.")

if __name__ == "__main__":
    main()