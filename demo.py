#!/usr/bin/env python3
"""
Eco-Pulse Hackathon Demo Script
Showcases the enhanced disaster response system with multiple scenarios
"""

import time
import json
from datetime import datetime
from main import run_disaster_scenario, DEMO_SCENARIOS

def run_hackathon_demo():
    """Run comprehensive hackathon demonstration."""
    
    print("🏆 ECO-PULSE HACKATHON DEMONSTRATION")
    print("🚨 AI-Powered Disaster Response System v2.0")
    print("=" * 70)
    print("🎯 Demonstrating real-time disaster response with:")
    print("   • Multi-agent AI coordination")
    print("   • Real-time weather integration")
    print("   • Historical pattern matching")
    print("   • Structured decision making")
    print("   • Professional report generation")
    print("=" * 70)
    
    # Demo scenarios in order of complexity
    demo_order = ["flood", "wildfire", "earthquake", "hurricane"]
    
    for i, scenario_name in enumerate(demo_order, 1):
        print(f"\n🎬 DEMO {i}/4: {scenario_name.upper()} SCENARIO")
        print("-" * 50)
        
        scenario = DEMO_SCENARIOS[scenario_name]
        
        print(f"📍 Location: {scenario['coordinates']}")
        print(f"👥 Population at Risk: {scenario['population']:,}")
        print(f"📝 Scenario: {scenario['description'][:100]}...")
        
        input(f"\n⏸️  Press Enter to run {scenario_name} scenario...")
        
        # Run the scenario
        start_time = time.time()
        report = run_disaster_scenario(
            scenario["description"],
            scenario["coordinates"],
            scenario["population"]
        )
        duration = time.time() - start_time
        
        print(f"\n✅ Scenario completed in {duration:.2f} seconds")
        
        if report:
            print(f"📊 Overall Confidence: {report.get('analysis_results', {}).get('overall_confidence', 0):.2%}")
            print(f"🚛 Resources Allocated: {len(report.get('resource_allocation', {}))}")
            print(f"📄 Report Generated: {report.get('session_id')}")
        
        if i < len(demo_order):
            print(f"\n⏳ Preparing next scenario...")
            time.sleep(2)
    
    print("\n" + "=" * 70)
    print("🎉 HACKATHON DEMO COMPLETE!")
    print("=" * 70)
    print("📈 Key Achievements Demonstrated:")
    print("   ✅ Real-time multi-agent coordination")
    print("   ✅ Integration with live weather APIs")
    print("   ✅ Historical disaster pattern matching")
    print("   ✅ Structured JSON/HTML report generation")
    print("   ✅ Professional-grade decision audit trail")
    print("   ✅ Multi-format communication outputs")
    print("   ✅ Performance metrics and optimization")
    print("   ✅ Free-tier implementation (zero cost)")
    
    print(f"\n📁 Generated Reports: Check ./reports/ directory")
    print(f"🌐 HTML Reports: Open in browser for full visualization")
    print(f"📊 JSON Reports: Machine-readable for integration")
    
    return True

def run_interactive_demo():
    """Run interactive demo for judges/audience."""
    
    print("🎤 INTERACTIVE DEMO MODE")
    print("=" * 50)
    
    while True:
        print("\n🎯 Available Demo Options:")
        print("1. Quick Flood Demo (30 seconds)")
        print("2. Comprehensive Wildfire Demo (60 seconds)")
        print("3. Multi-Scenario Comparison")
        print("4. Custom Scenario Input")
        print("5. Performance Benchmarks")
        print("6. Exit Demo")
        
        choice = input("\n🎮 Select demo option (1-6): ").strip()
        
        if choice == "1":
            print("\n🌊 Running Quick Flood Demo...")
            scenario = DEMO_SCENARIOS["flood"]
            run_disaster_scenario(scenario["description"], scenario["coordinates"], scenario["population"])
            
        elif choice == "2":
            print("\n🔥 Running Comprehensive Wildfire Demo...")
            scenario = DEMO_SCENARIOS["wildfire"]
            run_disaster_scenario(scenario["description"], scenario["coordinates"], scenario["population"])
            
        elif choice == "3":
            print("\n📊 Running Multi-Scenario Comparison...")
            results = {}
            for name, scenario in DEMO_SCENARIOS.items():
                print(f"\n🔄 Processing {name}...")
                start = time.time()
                report = run_disaster_scenario(scenario["description"], scenario["coordinates"], scenario["population"])
                duration = time.time() - start
                
                results[name] = {
                    "duration": duration,
                    "confidence": report.get('analysis_results', {}).get('overall_confidence', 0) if report else 0,
                    "resources": len(report.get('resource_allocation', {})) if report else 0
                }
            
            print("\n📈 COMPARISON RESULTS:")
            print("-" * 40)
            for name, metrics in results.items():
                print(f"{name.title():12} | {metrics['duration']:6.2f}s | {metrics['confidence']:6.2%} | {metrics['resources']:2d} resources")
            
        elif choice == "4":
            print("\n✏️  Custom Scenario Input:")
            description = input("📝 Enter disaster description: ")
            try:
                lat = float(input("🌍 Latitude: "))
                lng = float(input("🌍 Longitude: "))
                pop = int(input("👥 Population: "))
                run_disaster_scenario(description, {"lat": lat, "lng": lng}, pop)
            except ValueError:
                print("❌ Invalid input, using defaults...")
                run_disaster_scenario(description)
                
        elif choice == "5":
            print("\n⚡ Performance Benchmarks:")
            benchmark_performance()
            
        elif choice == "6":
            print("\n👋 Demo completed. Thank you!")
            break
            
        else:
            print("❌ Invalid choice. Please select 1-6.")

def benchmark_performance():
    """Run performance benchmarks for the system."""
    
    print("🏃 Running Performance Benchmarks...")
    print("-" * 40)
    
    # Test different scenario complexities
    scenarios = [
        ("Simple", "Minor flooding in residential area", {"lat": 40.7128, "lng": -74.0060}, 1000),
        ("Medium", "Moderate wildfire approaching suburban neighborhoods", {"lat": 34.0522, "lng": -118.2437}, 10000),
        ("Complex", "Major earthquake with multiple infrastructure failures", {"lat": 37.7749, "lng": -122.4194}, 100000)
    ]
    
    results = []
    
    for complexity, description, coords, population in scenarios:
        print(f"\n🔄 Testing {complexity} scenario...")
        
        start_time = time.time()
        report = run_disaster_scenario(description, coords, population)
        duration = time.time() - start_time
        
        results.append({
            "complexity": complexity,
            "duration": duration,
            "confidence": report.get('analysis_results', {}).get('overall_confidence', 0) if report else 0,
            "population": population
        })
    
    print("\n📊 BENCHMARK RESULTS:")
    print("-" * 50)
    print("Complexity | Duration | Confidence | Population")
    print("-" * 50)
    
    for result in results:
        print(f"{result['complexity']:10} | {result['duration']:8.2f}s | {result['confidence']:10.2%} | {result['population']:,}")
    
    avg_duration = sum(r['duration'] for r in results) / len(results)
    avg_confidence = sum(r['confidence'] for r in results) / len(results)
    
    print("-" * 50)
    print(f"Average    | {avg_duration:8.2f}s | {avg_confidence:10.2%} | -")
    print("\n✅ Benchmark complete!")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        run_interactive_demo()
    elif len(sys.argv) > 1 and sys.argv[1] == "--benchmark":
        benchmark_performance()
    else:
        run_hackathon_demo()