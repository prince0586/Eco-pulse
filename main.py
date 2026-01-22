import json
import time
import warnings
from datetime import datetime
from langgraph.graph import StateGraph, END, START
from langchain_core.messages import HumanMessage
from state import EcoPulseState
from agents import vision_agent, signal_agent, logistics_agent, medical_agent, auditor_node, communicator_agent
from output_formatter import generate_html_report, generate_ascii_map, export_to_json

# Suppress Pydantic v1 compatibility warnings for Python 3.14+
warnings.filterwarnings("ignore", message=".*Pydantic V1 functionality.*")
warnings.filterwarnings("ignore", category=UserWarning, module="langchain_core._api.deprecation")

def create_disaster_response_graph():
    """Create the enhanced disaster response workflow graph."""
    builder = StateGraph(EcoPulseState)

    # Add all agents
    builder.add_node("vision", vision_agent)
    builder.add_node("signal", signal_agent)
    builder.add_node("logistics", logistics_agent)
    builder.add_node("medical", medical_agent)
    builder.add_node("auditor", auditor_node)
    builder.add_node("communicator", communicator_agent)

    # Define enhanced flow
    builder.add_edge(START, "vision")
    builder.add_edge("vision", "signal")
    builder.add_edge("signal", "logistics")
    builder.add_edge("logistics", "medical")
    builder.add_edge("medical", "auditor")

    # Conditional edge with retry logic
    builder.add_conditional_edges(
        "auditor",
        lambda x: "approved" if x.get("audit_status") == "approved" else "retry",
        {
            "approved": "communicator",
            "retry": "logistics"  # Retry logistics if not approved
        }
    )
    builder.add_edge("communicator", END)

    return builder.compile()

def run_disaster_scenario(scenario_description: str, coordinates: dict = None, population: int = None):
    """Run a complete disaster response scenario with enhanced output."""
    
    print("🚨 ECO-PULSE DISASTER RESPONSE SYSTEM v2.0")
    print("=" * 60)
    print(f"⏰ Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📍 Scenario: {scenario_description}")
    if coordinates:
        print(f"🌍 Coordinates: {coordinates['lat']}, {coordinates['lng']}")
    if population:
        print(f"👥 Estimated Population: {population:,}")
    print("=" * 60)
    
    # Initialize the graph
    app = create_disaster_response_graph()
    
    # Prepare input with enhanced metadata
    inputs = {
        "messages": [HumanMessage(content=scenario_description)],
        "affected_coordinates": coordinates or {"lat": 40.7128, "lng": -74.0060},
        "affected_population": population,
        "session_id": f"eco-pulse-{int(time.time())}",
        "timestamp": datetime.now().isoformat(),
        "audit_status": "pending"
    }
    
    # Track processing stages
    stage_times = {}
    total_start = time.time()
    
    # Execute the workflow with real-time updates
    final_state = {**inputs}  # Start with initial inputs
    for i, output in enumerate(app.stream(inputs)):
        for node_name, node_output in output.items():
            stage_start = time.time()
            
            print(f"\n🔄 STAGE {i+1}: {node_name.upper()}")
            print("-" * 40)
            
            # Accumulate state from each agent
            final_state.update(node_output)
            
            # Display structured output based on agent type
            if node_name == "vision":
                display_vision_output(node_output)
            elif node_name == "signal":
                display_signal_output(node_output)
            elif node_name == "logistics":
                display_logistics_output(node_output)
            elif node_name == "medical":
                display_medical_output(node_output)
            elif node_name == "auditor":
                display_audit_output(node_output)
            elif node_name == "communicator":
                display_communication_output(node_output)
            
            stage_times[node_name] = time.time() - stage_start
            print(f"⏱️  Processing time: {stage_times[node_name]:.2f}s")
    
    total_time = time.time() - total_start
    
    # Generate comprehensive outputs
    print("\n" + "=" * 60)
    print("📊 GENERATING COMPREHENSIVE REPORTS")
    print("=" * 60)
    
    if final_state and final_state.get("structured_report"):
        # Export JSON report
        json_file = export_to_json(final_state["structured_report"])
        print(f"📄 JSON Report: {json_file}")
        
        # Generate HTML report
        html_file = generate_html_report(final_state["structured_report"])
        print(f"🌐 HTML Report: {html_file}")
        
        # Generate ASCII map
        if coordinates:
            ascii_map = generate_ascii_map(coordinates, final_state.get("resource_requirements", {}))
            print(f"🗺️  ASCII Map Generated")
            print(ascii_map)
        
        # Display performance metrics
        print(f"\n⚡ PERFORMANCE METRICS")
        print(f"Total Processing Time: {total_time:.2f}s")
        print(f"Average Stage Time: {sum(stage_times.values())/len(stage_times):.2f}s")
        print(f"Fastest Stage: {min(stage_times.items(), key=lambda x: x[1])[0]} ({min(stage_times.values()):.2f}s)")
        print(f"Slowest Stage: {max(stage_times.items(), key=lambda x: x[1])[0]} ({max(stage_times.values()):.2f}s)")
        
        return final_state["structured_report"]
    
    return None

def display_vision_output(output):
    """Display formatted vision agent output."""
    if output.get("disaster_type"):
        print(f"🔍 Disaster Type: {output['disaster_type'].value.upper()}")
    if output.get("severity_level"):
        print(f"⚠️  Severity: {output['severity_level'].value.upper()}")
    if output.get("vision_confidence"):
        print(f"📊 Confidence: {output['vision_confidence']:.2%}")
    if output.get("affected_population"):
        print(f"👥 Affected Population: {output['affected_population']:,}")

def display_signal_output(output):
    """Display formatted signal agent output."""
    print(f"📡 Signal Severity: {output.get('signal_severity', 'Unknown')}")
    if output.get("historical_matches"):
        print(f"📚 Historical Matches: {len(output['historical_matches'])}")
        for i, match in enumerate(output["historical_matches"][:2]):
            similarity = match.get('similarity', match.get('similarity_score', 0))
            event = match.get('event', match.get('relevance', 'Historical event'))
            print(f"   {i+1}. Similarity: {similarity:.2%} - {event}")

def display_logistics_output(output):
    """Display formatted logistics output."""
    logistics_plan = output.get("logistics_plan", {})
    if isinstance(logistics_plan, dict) and "resource_requirements" in logistics_plan:
        print("🚛 Resource Requirements:")
        for resource, details in logistics_plan["resource_requirements"].items():
            print(f"   • {resource.title()}: {details.get('units', 'N/A')} {details.get('type', '')} (ETA: {details.get('eta', 'TBD')})")
    
    if output.get("logistics_confidence"):
        print(f"📊 Logistics Confidence: {output['logistics_confidence']:.2%}")

def display_medical_output(output):
    """Display formatted medical output."""
    medical = output.get("medical_assessment", {})
    if isinstance(medical, dict):
        if "estimated_casualties" in medical:
            casualties = medical["estimated_casualties"]
            print(f"🏥 Estimated Casualties:")
            for severity, count in casualties.items():
                print(f"   • {severity.title()}: {count}")
        
        if "hospital_capacity" in medical:
            capacity = medical["hospital_capacity"]
            print(f"🏥 Hospital Status: {capacity.get('status', 'Unknown')}")
            print(f"   • Available Beds: {capacity.get('available_beds', 'N/A')}")

def display_audit_output(output):
    """Display formatted audit output."""
    print(f"✅ Audit Status: {output.get('audit_status', 'Unknown').upper()}")
    if output.get("decision_rationale"):
        print(f"📝 Rationale: {output['decision_rationale']}")
    
    confidence_scores = output.get("confidence_scores", {})
    if confidence_scores:
        print("📊 Confidence Breakdown:")
        for metric, score in confidence_scores.items():
            print(f"   • {metric.replace('_', ' ').title()}: {score:.2%}")

def display_communication_output(output):
    """Display formatted communication output."""
    if output.get("public_alert"):
        print("📢 PUBLIC ALERT:")
        print(f"   {output['public_alert']}")
    
    report = output.get("structured_report", {})
    if report:
        print(f"📋 Session ID: {report.get('session_id', 'N/A')}")
        print(f"⏱️  Total Processing: {report.get('processing_metrics', {}).get('total_time', 0):.2f}s")

# Predefined scenarios for testing
DEMO_SCENARIOS = {
    "flood": {
        "description": "Heavy rainfall has caused the Riverside District to flood. Water levels are rising rapidly, and several residential areas are now inaccessible by road. Emergency services report multiple calls for assistance from trapped residents.",
        "coordinates": {"lat": 40.7589, "lng": -73.9851},
        "population": 25000
    },
    "wildfire": {
        "description": "A fast-moving wildfire has broken out in the Pine Valley area due to extreme heat and dry conditions. Strong winds are pushing the fire toward residential neighborhoods. Evacuation orders may be necessary.",
        "coordinates": {"lat": 34.0522, "lng": -118.2437},
        "population": 15000
    },
    "earthquake": {
        "description": "A magnitude 6.2 earthquake has struck the metropolitan area. Initial reports indicate structural damage to several buildings and potential infrastructure failures. Aftershocks are expected.",
        "coordinates": {"lat": 37.7749, "lng": -122.4194},
        "population": 50000
    },
    "hurricane": {
        "description": "Hurricane Maria is approaching the coastal region with Category 3 winds. Storm surge warnings are in effect, and widespread power outages are anticipated. Mandatory evacuations are underway.",
        "coordinates": {"lat": 25.7617, "lng": -80.1918},
        "population": 75000
    }
}

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] in DEMO_SCENARIOS:
        # Run predefined scenario
        scenario_name = sys.argv[1]
        scenario = DEMO_SCENARIOS[scenario_name]
        print(f"🎯 Running {scenario_name.upper()} scenario...")
        
        report = run_disaster_scenario(
            scenario["description"],
            scenario["coordinates"],
            scenario["population"]
        )
    else:
        # Interactive mode
        print("🎯 Available scenarios: flood, wildfire, earthquake, hurricane")
        print("Usage: python main.py [scenario_name]")
        print("Or run without arguments for custom input:")
        
        if len(sys.argv) == 1:
            custom_description = input("\n📝 Enter disaster description: ")
            try:
                lat = float(input("🌍 Enter latitude: "))
                lng = float(input("🌍 Enter longitude: "))
                pop = int(input("👥 Enter affected population: "))
                
                report = run_disaster_scenario(
                    custom_description,
                    {"lat": lat, "lng": lng},
                    pop
                )
            except ValueError:
                print("❌ Invalid input. Running with default values...")
                report = run_disaster_scenario(custom_description)