#!/usr/bin/env python3
"""
AI Safety Plans Comparison - Command Line Interface

Unified CLI for running analysis, comparisons, and data collection.
"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from config import get_config, init_config, Config
from document_loader import DocumentLoader, Document
from analyzer import Analyzer, FrameworkLoader, DimensionScore
from comparator import Comparator
from data_collector import DataCollector, generate_collection_report


def cmd_analyze(args, config: Config):
    """Run analysis for a lab or all labs."""
    loader = DocumentLoader(str(config.paths.labs_dir))
    analyzer = Analyzer(str(config.paths.framework_dir))
    
    # Determine which labs to analyze
    if args.all:
        labs = loader.get_available_labs()
    elif args.lab:
        labs = [args.lab]
    else:
        print("Error: Specify --lab <lab_id> or --all")
        return 1
    
    if not labs:
        print("No labs found to analyze.")
        return 1
    
    print(f"Analyzing {len(labs)} lab(s)...")
    
    for lab_id in labs:
        print(f"\n{'='*60}")
        print(f"Analyzing: {lab_id}")
        print('='*60)
        
        # Load documents
        documents = loader.load_lab_documents(lab_id)
        if not documents:
            print(f"  No documents found for {lab_id}")
            continue
        
        print(f"  Loaded {len(documents)} document(s)")
        
        # Get lab name from manifest or fallback
        lab_dir = config.paths.labs_dir / lab_id
        manifest_path = lab_dir / "manifest.json"
        lab_name = lab_id.title()
        if manifest_path.exists():
            with open(manifest_path) as f:
                manifest = json.load(f)
                lab_name = manifest.get("lab_name", lab_name)
        
        # Analyze each dimension
        dimension_scores = {}
        doc_contents = [doc.content for doc in documents]
        
        for dim in analyzer.framework.get_all_dimensions():
            dim_id = dim["id"]
            if config.verbose:
                print(f"  Analyzing dimension: {dim['name']}")
            
            # Use LLM if configured, otherwise manual placeholder
            if config.analysis.use_llm and config.llm.api_key:
                # Import LLM client dynamically
                from llm_integration import OpenAIClient, AnthropicClient
                
                if config.llm.provider == "openai":
                    client = OpenAIClient(
                        api_key=config.llm.api_key,
                        model=config.llm.model,
                        temperature=config.llm.temperature
                    )
                elif config.llm.provider == "anthropic":
                    client = AnthropicClient(
                        api_key=config.llm.api_key,
                        model=config.llm.model,
                        temperature=config.llm.temperature
                    )
                else:
                    client = None
                
                score = analyzer.analyze_dimension(dim_id, doc_contents, client)
            else:
                # Manual mode - create placeholder score
                score = DimensionScore(
                    dimension_id=dim_id,
                    score=0,
                    confidence="low",
                    gaps=["Manual analysis required"]
                )
            
            dimension_scores[dim_id] = score
        
        # Create and save evaluation
        evaluation = analyzer.create_evaluation(
            lab_id=lab_id,
            lab_name=lab_name,
            dimension_scores=dimension_scores,
            sources=[doc.source_url or doc.title for doc in documents]
        )
        
        output_path = analyzer.save_evaluation(
            evaluation, 
            str(config.paths.evaluations_dir)
        )
        
        print(f"  Overall score: {evaluation.overall_score:.2f}")
        print(f"  Saved to: {output_path}")
    
    print(f"\n{'='*60}")
    print("Analysis complete!")
    return 0


def cmd_compare(args, config: Config):
    """Generate comparison matrix."""
    print("Generating comparison matrix...")
    
    comparator = Comparator(
        evaluations_dir=str(config.paths.evaluations_dir),
        framework_dir=str(config.paths.framework_dir)
    )
    
    if not comparator.evaluations:
        print("No evaluations found. Run 'analyze' first.")
        return 1
    
    print(f"Loaded {len(comparator.evaluations)} evaluation(s)")
    
    # Generate overall comparison
    overall = comparator.compare_overall()
    
    print("\nOverall Rankings:")
    print("-" * 50)
    for r in overall["rankings"]:
        bar = "#" * int(r["overall_score"] * 5)
        print(f"  {r['rank']}. {r['lab_name']:15} {r['overall_score']:.2f} {bar}")
    
    print(f"\n  Average: {overall['average_score']:.2f}")
    
    # Save comparison
    output_path = comparator.save_comparison(
        str(config.paths.data_dir / "comparison.json")
    )
    print(f"\nSaved to: {output_path}")
    
    # Generate markdown report if requested
    if args.markdown:
        md_path = config.paths.data_dir / "comparison_report.md"
        _generate_markdown_report(comparator, md_path)
        print(f"Markdown report: {md_path}")
    
    return 0


def _generate_markdown_report(comparator: Comparator, output_path: Path):
    """Generate a markdown comparison report."""
    overall = comparator.compare_overall()
    matrix = comparator.generate_comparison_matrix()
    
    report = f"""# AI Safety Plans Comparison Report

*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*

## Overall Rankings

| Rank | Lab | Score |
|------|-----|-------|
"""
    
    for r in overall["rankings"]:
        report += f"| {r['rank']} | {r['lab_name']} | {r['overall_score']:.2f} |\n"
    
    report += f"\n**Average Score:** {overall['average_score']:.2f}\n\n"
    
    # Add dimension matrix
    report += "## Dimension Scores\n\n"
    labs = matrix["labs"]
    
    report += "| Dimension |"
    for lab in labs:
        report += f" {lab} |"
    report += "\n|-----------|" + "------|" * len(labs) + "\n"
    
    for dim_id, dim_data in matrix["dimensions"].items():
        report += f"| {dim_data['name']} |"
        for lab in labs:
            score = dim_data["scores"].get(lab, "-")
            if score is not None:
                report += f" {score} |"
            else:
                report += " - |"
        report += "\n"
    
    with open(output_path, "w") as f:
        f.write(report)


def cmd_collect(args, config: Config):
    """Data collection commands."""
    collector = DataCollector(str(config.paths.labs_dir))
    
    if args.subcommand == "status":
        print("Collection Status:")
        print("-" * 60)
        all_status = collector.get_all_collection_status()
        for lab_id, status in all_status.items():
            docs = status.get("documents_collected", 0)
            total = status.get("total_known_sources", "?")
            print(f"  {lab_id:15} {docs}/{total} documents")
    
    elif args.subcommand == "validate":
        print("Validating collections...")
        labs = collector.get_all_collection_status().keys()
        for lab_id in labs:
            result = collector.validate_collection(lab_id)
            status = "[OK]" if result["valid"] else "[FAIL]"
            print(f"  {status} {lab_id}: {result.get('message', 'OK')}")
    
    elif args.subcommand == "report":
        print(generate_collection_report(str(config.paths.labs_dir)))
    
    elif args.subcommand == "checklist":
        print(collector.generate_collection_checklist())
    
    else:
        print("Unknown subcommand. Use: status, validate, report, checklist")
        return 1
    
    return 0


def cmd_export(args, config: Config):
    """Export data in various formats."""
    comparator = Comparator(
        evaluations_dir=str(config.paths.evaluations_dir),
        framework_dir=str(config.paths.framework_dir)
    )
    
    if not comparator.evaluations:
        print("No evaluations to export.")
        return 1
    
    output_dir = config.paths.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if args.format == "json":
        output_path = output_dir / "export.json"
        comparison = {
            "matrix": comparator.generate_comparison_matrix(),
            "overall": comparator.compare_overall(),
            "metadata": {
                "export_date": datetime.now().isoformat(),
                "labs_count": len(comparator.evaluations)
            }
        }
        with open(output_path, "w") as f:
            json.dump(comparison, f, indent=2)
        print(f"Exported to: {output_path}")
    
    elif args.format == "csv":
        output_path = output_dir / "export.csv"
        matrix = comparator.generate_comparison_matrix()
        
        with open(output_path, "w") as f:
            # Header
            f.write("dimension," + ",".join(matrix["labs"]) + "\n")
            # Data
            for dim_id, dim_data in matrix["dimensions"].items():
                row = [dim_data["name"]]
                for lab in matrix["labs"]:
                    score = dim_data["scores"].get(lab, "")
                    row.append(str(score) if score is not None else "")
                f.write(",".join(row) + "\n")
        
        print(f"Exported to: {output_path}")
    
    elif args.format == "markdown":
        output_path = output_dir / "export.md"
        _generate_markdown_report(comparator, output_path)
        print(f"Exported to: {output_path}")
    
    else:
        print(f"Unknown format: {args.format}")
        return 1
    
    return 0


def cmd_info(args, config: Config):
    """Show system information."""
    print("AI Safety Plans Comparison System")
    print("=" * 40)
    
    print(f"\nConfiguration:")
    print(f"  LLM Provider: {config.llm.provider}")
    print(f"  LLM Model: {config.llm.model}")
    print(f"  API Key: {'[Set]' if config.llm.api_key else '[Not set]'}")
    
    print(f"\nPaths:")
    print(f"  Framework: {config.paths.framework_dir}")
    print(f"  Labs: {config.paths.labs_dir}")
    print(f"  Evaluations: {config.paths.evaluations_dir}")
    
    print(f"\nFramework:")
    try:
        framework = FrameworkLoader(str(config.paths.framework_dir))
        dims = framework.get_all_dimensions()
        cats = framework.get_categories()
        print(f"  Dimensions: {len(dims)}")
        print(f"  Categories: {len(cats)}")
    except Exception as e:
        print(f"  Error loading framework: {e}")
    
    print(f"\nData:")
    loader = DocumentLoader(str(config.paths.labs_dir))
    labs = loader.get_available_labs()
    print(f"  Labs: {len(labs)} ({', '.join(labs)})")
    
    evals_dir = config.paths.evaluations_dir
    if evals_dir.exists():
        evals = list(evals_dir.glob("*.json"))
        print(f"  Evaluations: {len(evals)}")
    
    # Validation
    issues = config.validate()
    if issues:
        print(f"\n[!] Issues:")
        for issue in issues:
            print(f"  - {issue}")
    
    return 0


def main():
    parser = argparse.ArgumentParser(
        prog="safety-compare",
        description="AI Safety Plans Comparison System"
    )
    parser.add_argument(
        "--config", "-c",
        help="Path to configuration file"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Verbose output"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze lab safety plans")
    analyze_parser.add_argument("--lab", "-l", help="Lab ID to analyze")
    analyze_parser.add_argument("--all", "-a", action="store_true", help="Analyze all labs")
    
    # compare command
    compare_parser = subparsers.add_parser("compare", help="Generate comparison matrix")
    compare_parser.add_argument("--markdown", "-m", action="store_true", help="Generate markdown report")
    
    # collect command
    collect_parser = subparsers.add_parser("collect", help="Data collection tools")
    collect_parser.add_argument("subcommand", choices=["status", "validate", "report", "checklist"])
    
    # export command
    export_parser = subparsers.add_parser("export", help="Export data")
    export_parser.add_argument("format", choices=["json", "csv", "markdown"])
    
    # info command
    subparsers.add_parser("info", help="Show system information")
    
    args = parser.parse_args()
    
    # Initialize configuration
    config = init_config(args.config)
    if args.verbose:
        config.verbose = True
    
    # Route to command
    if args.command == "analyze":
        return cmd_analyze(args, config)
    elif args.command == "compare":
        return cmd_compare(args, config)
    elif args.command == "collect":
        return cmd_collect(args, config)
    elif args.command == "export":
        return cmd_export(args, config)
    elif args.command == "info":
        return cmd_info(args, config)
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    sys.exit(main())
