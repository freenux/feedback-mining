"""Main entry point for feedback analysis."""
import json
from pathlib import Path
from dotenv import load_dotenv
from src.analyzer import FeedbackAnalyzer


def main():
    load_dotenv(override=True)
    # Load sample feedbacks
    data_path = Path(__file__).parent.parent / "data" / "sample_feedbacks.json"
    with open(data_path) as f:
        feedbacks = json.load(f)
    
    print(f"Analyzing {len(feedbacks)} feedbacks...\n")
    
    analyzer = FeedbackAnalyzer()
    results = analyzer.analyze_batch(feedbacks)
    
    # Save results
    output_dir = Path(__file__).parent.parent / "output"
    output_dir.mkdir(exist_ok=True)
    with open(output_dir / "analysis_results.json", "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    # Print summary
    print("=" * 60)
    print("ANALYSIS SUMMARY")
    print("=" * 60)
    
    for r in results:
        print(f"\n[{r['detected_language'].upper()}] {r['category'].upper()} | {r['severity']}")
        print(f"  Original: {r['original_text'][:50]}...")
        print(f"  Summary: {r['english_summary']}")
        print(f"  Features: {', '.join(r['feature_mentioned'])}")
    
    # Stats
    print("\n" + "=" * 60)
    print("STATS")
    print("=" * 60)
    categories = {}
    for r in results:
        cat = r["category"]
        categories[cat] = categories.get(cat, 0) + 1
    for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {count}")
    
    print(f"\nResults saved to output/analysis_results.json")


if __name__ == "__main__":
    main()
