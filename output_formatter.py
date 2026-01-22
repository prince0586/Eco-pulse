"""
Enhanced output formatting for Eco-Pulse disaster response system.
Generates professional reports in multiple formats for hackathon demonstration.
"""

import json
import os
import webbrowser
import subprocess
from datetime import datetime
from typing import Dict, Any, List

def open_html_in_browser(filepath: str) -> bool:
    """
    Open HTML file in default browser using multiple fallback methods.
    Returns True if successful, False otherwise.
    """
    abs_path = os.path.abspath(filepath)
    
    # Convert to file:// URL for cross-platform compatibility
    file_url = f"file:///{abs_path.replace(os.sep, '/')}"
    
    # Method 1: webbrowser module (most reliable)
    try:
        webbrowser.open(file_url)
        print(f"✅ HTML report opened in browser: {abs_path}")
        return True
    except Exception as e:
        print(f"⚠️  webbrowser method failed: {e}")
    
    # Method 2: os.startfile (Windows specific)
    if os.name == 'nt':
        try:
            os.startfile(abs_path)
            print(f"✅ HTML report opened with os.startfile: {abs_path}")
            return True
        except Exception as e:
            print(f"⚠️  os.startfile method failed: {e}")
    
    # Method 3: subprocess with platform-specific commands
    try:
        if os.name == 'nt':  # Windows
            subprocess.run(['start', '', abs_path], shell=True, check=True)
        elif os.name == 'posix':  # Linux/Mac
            subprocess.run(['xdg-open', abs_path], check=True)
        else:
            raise OSError("Unsupported operating system")
        
        print(f"✅ HTML report opened with subprocess: {abs_path}")
        return True
    except Exception as e:
        print(f"⚠️  subprocess method failed: {e}")
    
    # All methods failed
    print(f"❌ Could not auto-open HTML report")
    print(f"💡 Please manually open: {abs_path}")
    return False

def export_to_json(report_data: Dict[str, Any], filename: str = None) -> str:
    """Export structured report to JSON file."""
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"eco_pulse_report_{timestamp}.json"
    
    filepath = os.path.join("reports", filename)
    os.makedirs("reports", exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(report_data, f, indent=2, ensure_ascii=False, default=str)
    
    return filepath

def generate_html_report(report_data: Dict[str, Any], filename: str = None) -> str:
    """Generate comprehensive HTML report with styling."""
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"eco_pulse_report_{timestamp}.html"
    
    filepath = os.path.join("reports", filename)
    os.makedirs("reports", exist_ok=True)
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Eco-Pulse Disaster Response Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
        }}
        .header .subtitle {{
            font-size: 1.2em;
            opacity: 0.9;
            margin-top: 10px;
        }}
        .content {{
            padding: 30px;
        }}
        .section {{
            margin-bottom: 30px;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #667eea;
            background: #f8f9fa;
        }}
        .section h2 {{
            color: #2c3e50;
            margin-top: 0;
            font-size: 1.5em;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .card {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            border-left: 4px solid #3498db;
        }}
        .card h3 {{
            margin-top: 0;
            color: #2c3e50;
        }}
        .metric {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid #ecf0f1;
        }}
        .metric:last-child {{
            border-bottom: none;
        }}
        .metric-value {{
            font-weight: bold;
            color: #e74c3c;
        }}
        .confidence-bar {{
            width: 100%;
            height: 20px;
            background: #ecf0f1;
            border-radius: 10px;
            overflow: hidden;
            margin: 10px 0;
        }}
        .confidence-fill {{
            height: 100%;
            background: linear-gradient(90deg, #e74c3c, #f39c12, #27ae60);
            transition: width 0.3s ease;
        }}
        .alert-box {{
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
        }}
        .alert-box h3 {{
            color: #856404;
            margin-top: 0;
        }}
        .timeline {{
            position: relative;
            padding-left: 30px;
        }}
        .timeline::before {{
            content: '';
            position: absolute;
            left: 15px;
            top: 0;
            bottom: 0;
            width: 2px;
            background: #3498db;
        }}
        .timeline-item {{
            position: relative;
            margin-bottom: 20px;
            padding: 15px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }}
        .timeline-item::before {{
            content: '';
            position: absolute;
            left: -22px;
            top: 20px;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: #3498db;
        }}
        .footer {{
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 20px;
        }}
        .status-badge {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: bold;
            text-transform: uppercase;
        }}
        .status-approved {{
            background: #d4edda;
            color: #155724;
        }}
        .status-critical {{
            background: #f8d7da;
            color: #721c24;
        }}
        .status-high {{
            background: #fff3cd;
            color: #856404;
        }}
        @media (max-width: 768px) {{
            .grid {{
                grid-template-columns: 1fr;
            }}
            .container {{
                margin: 10px;
                border-radius: 10px;
            }}
            .header {{
                padding: 20px;
            }}
            .content {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚨 ECO-PULSE</h1>
            <div class="subtitle">AI-Powered Disaster Response System</div>
            <div style="margin-top: 15px; font-size: 1em;">
                Session: {report_data.get('session_id', 'N/A')} | 
                Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>
        
        <div class="content">
            {generate_disaster_summary_section(report_data)}
            {generate_analysis_section(report_data)}
            {generate_resource_section(report_data)}
            {generate_timeline_section(report_data)}
            {generate_communications_section(report_data)}
            {generate_metrics_section(report_data)}
        </div>
        
        <div class="footer">
            <p>Generated by Eco-Pulse v2.0 | AI-Powered Disaster Response | 
            <a href="https://github.com/your-repo" style="color: #3498db;">View on GitHub</a></p>
        </div>
    </div>
</body>
</html>
    """
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Try to open the HTML file in browser
    try:
        open_html_in_browser(filepath)
    except Exception as e:
        print(f"⚠️  Could not auto-open HTML report: {e}")
        print(f"💡 Please manually open: {os.path.abspath(filepath)}")
    
    return filepath

def generate_disaster_summary_section(report_data: Dict[str, Any]) -> str:
    """Generate disaster summary section HTML."""
    disaster_summary = report_data.get('disaster_summary', {})
    
    disaster_type = disaster_summary.get('type', 'Unknown').title()
    severity = disaster_summary.get('severity', 'Unknown').title()
    population = disaster_summary.get('population_affected', 0)
    coordinates = disaster_summary.get('coordinates', {})
    
    severity_class = f"status-{severity.lower()}" if severity.lower() in ['critical', 'high'] else "status-approved"
    
    return f"""
    <div class="section">
        <h2>📊 Disaster Summary</h2>
        <div class="grid">
            <div class="card">
                <h3>Incident Details</h3>
                <div class="metric">
                    <span>Disaster Type:</span>
                    <span class="metric-value">{disaster_type}</span>
                </div>
                <div class="metric">
                    <span>Severity Level:</span>
                    <span class="status-badge {severity_class}">{severity}</span>
                </div>
                <div class="metric">
                    <span>Affected Population:</span>
                    <span class="metric-value">{population:,}</span>
                </div>
            </div>
            <div class="card">
                <h3>Location Information</h3>
                <div class="metric">
                    <span>Latitude:</span>
                    <span class="metric-value">{coordinates.get('lat', 'N/A')}</span>
                </div>
                <div class="metric">
                    <span>Longitude:</span>
                    <span class="metric-value">{coordinates.get('lng', 'N/A')}</span>
                </div>
                <div class="metric">
                    <span>Timestamp:</span>
                    <span class="metric-value">{report_data.get('timestamp', 'N/A')[:19]}</span>
                </div>
            </div>
        </div>
    </div>
    """

def generate_analysis_section(report_data: Dict[str, Any]) -> str:
    """Generate analysis results section HTML."""
    analysis = report_data.get('analysis_results', {})
    
    vision_conf = analysis.get('vision_confidence', 0) * 100
    logistics_conf = analysis.get('logistics_confidence', 0) * 100
    overall_conf = analysis.get('overall_confidence', 0) * 100
    
    return f"""
    <div class="section">
        <h2>🔍 Analysis Results</h2>
        <div class="grid">
            <div class="card">
                <h3>Vision Analysis</h3>
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: {vision_conf}%"></div>
                </div>
                <p>Confidence: {vision_conf:.1f}%</p>
            </div>
            <div class="card">
                <h3>Logistics Planning</h3>
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: {logistics_conf}%"></div>
                </div>
                <p>Confidence: {logistics_conf:.1f}%</p>
            </div>
            <div class="card">
                <h3>Overall Assessment</h3>
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: {overall_conf}%"></div>
                </div>
                <p>Confidence: {overall_conf:.1f}%</p>
            </div>
        </div>
    </div>
    """

def generate_resource_section(report_data: Dict[str, Any]) -> str:
    """Generate resource allocation section HTML."""
    resources = report_data.get('resource_allocation', {})
    
    if not resources:
        return ""
    
    resource_cards = ""
    for resource_type, details in resources.items():
        if isinstance(details, dict):
            units = details.get('units', 'N/A')
            resource_type_name = details.get('type', resource_type)
            priority = details.get('priority', 'medium')
            eta = details.get('eta', 'TBD')
            
            priority_class = f"status-{priority}" if priority in ['critical', 'high'] else "status-approved"
            
            resource_cards += f"""
            <div class="card">
                <h3>{resource_type.title()}</h3>
                <div class="metric">
                    <span>Units Required:</span>
                    <span class="metric-value">{units}</span>
                </div>
                <div class="metric">
                    <span>Type:</span>
                    <span>{resource_type_name}</span>
                </div>
                <div class="metric">
                    <span>Priority:</span>
                    <span class="status-badge {priority_class}">{priority}</span>
                </div>
                <div class="metric">
                    <span>ETA:</span>
                    <span class="metric-value">{eta}</span>
                </div>
            </div>
            """
    
    return f"""
    <div class="section">
        <h2>🚛 Resource Allocation</h2>
        <div class="grid">
            {resource_cards}
        </div>
    </div>
    """

def generate_timeline_section(report_data: Dict[str, Any]) -> str:
    """Generate deployment timeline section HTML."""
    timeline = report_data.get('timeline', {})
    
    if not timeline:
        return ""
    
    timeline_items = ""
    for phase, description in timeline.items():
        timeline_items += f"""
        <div class="timeline-item">
            <h4>{phase.replace('_', ' ').title()}</h4>
            <p>{description}</p>
        </div>
        """
    
    return f"""
    <div class="section">
        <h2>⏰ Deployment Timeline</h2>
        <div class="timeline">
            {timeline_items}
        </div>
    </div>
    """

def generate_communications_section(report_data: Dict[str, Any]) -> str:
    """Generate communications section HTML."""
    communications = report_data.get('communications', {})
    
    if not communications:
        return ""
    
    public_alert = communications.get('public_alert', 'No alert generated')
    sms_alert = communications.get('sms_alert', 'No SMS alert')
    
    return f"""
    <div class="section">
        <h2>📢 Public Communications</h2>
        <div class="alert-box">
            <h3>Public Alert</h3>
            <p>{public_alert}</p>
        </div>
        <div class="card">
            <h3>SMS Alert (160 chars)</h3>
            <p><strong>{sms_alert}</strong></p>
        </div>
    </div>
    """

def generate_metrics_section(report_data: Dict[str, Any]) -> str:
    """Generate performance metrics section HTML."""
    metrics = report_data.get('processing_metrics', {})
    audit = report_data.get('decision_audit', {})
    
    total_time = metrics.get('total_time', 0)
    agents_count = len(metrics.get('agents_involved', []))
    audit_status = audit.get('status', 'Unknown')
    
    status_class = "status-approved" if audit_status == "approved" else "status-critical"
    
    return f"""
    <div class="section">
        <h2>⚡ Performance Metrics</h2>
        <div class="grid">
            <div class="card">
                <h3>Processing Performance</h3>
                <div class="metric">
                    <span>Total Processing Time:</span>
                    <span class="metric-value">{total_time:.2f}s</span>
                </div>
                <div class="metric">
                    <span>Agents Involved:</span>
                    <span class="metric-value">{agents_count}</span>
                </div>
                <div class="metric">
                    <span>Average per Agent:</span>
                    <span class="metric-value">{total_time/max(agents_count, 1):.2f}s</span>
                </div>
            </div>
            <div class="card">
                <h3>Decision Audit</h3>
                <div class="metric">
                    <span>Audit Status:</span>
                    <span class="status-badge {status_class}">{audit_status}</span>
                </div>
                <div class="metric">
                    <span>Rationale:</span>
                    <span>{audit.get('rationale', 'No rationale provided')[:50]}...</span>
                </div>
            </div>
        </div>
    </div>
    """

def generate_ascii_map(coordinates: Dict[str, float], resources: Dict[str, Any]) -> str:
    """Generate ASCII map showing affected area and resource deployment."""
    lat, lng = coordinates.get('lat', 0), coordinates.get('lng', 0)
    
    # Simple ASCII map representation
    map_template = f"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    DISASTER RESPONSE MAP                     ║
    ║                                                              ║
    ║  Location: {lat:.4f}, {lng:.4f}                        ║
    ║                                                              ║
    ║    🏥 Medical Units     🚛 Supply Drops     🚁 Rescue Teams  ║
    ║                                                              ║
    ║         ┌─────────────────────────────────┐                 ║
    ║         │                                 │                 ║
    ║         │        🔥 AFFECTED AREA 🔥      │                 ║
    ║    🚛   │                                 │   🏥            ║
    ║         │             ⚠️                  │                 ║
    ║         │                                 │                 ║
    ║         └─────────────────────────────────┘                 ║
    ║    🚁                                           🚛          ║
    ║                                                              ║
    ║  Legend:                                                     ║
    ║  🔥 = Disaster Zone    🏥 = Medical    🚛 = Supplies        ║
    ║  🚁 = Rescue Teams     ⚠️ = Epicenter  📡 = Command Center  ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    
    Resource Deployment Summary:
    """
    
    # Add resource summary
    for resource_type, details in resources.items():
        if isinstance(details, dict):
            units = details.get('units', 'N/A')
            eta = details.get('eta', 'TBD')
            map_template += f"    • {resource_type.title()}: {units} units (ETA: {eta})\n"
    
    return map_template

def generate_markdown_report(report_data: Dict[str, Any]) -> str:
    """Generate markdown report for GitHub/documentation."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    markdown = f"""# 🚨 Eco-Pulse Disaster Response Report

**Generated:** {timestamp}  
**Session ID:** {report_data.get('session_id', 'N/A')}

## 📊 Executive Summary

{generate_markdown_summary(report_data)}

## 🔍 Detailed Analysis

{generate_markdown_analysis(report_data)}

## 🚛 Resource Allocation

{generate_markdown_resources(report_data)}

## ⏰ Timeline

{generate_markdown_timeline(report_data)}

## 📢 Communications

{generate_markdown_communications(report_data)}

## ⚡ Performance Metrics

{generate_markdown_metrics(report_data)}

---
*Generated by Eco-Pulse v2.0 - AI-Powered Disaster Response System*
"""
    
    # Save markdown file
    timestamp_file = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join("reports", f"eco_pulse_report_{timestamp_file}.md")
    os.makedirs("reports", exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(markdown)
    
    return filepath

def generate_markdown_summary(report_data: Dict[str, Any]) -> str:
    """Generate markdown summary section."""
    disaster_summary = report_data.get('disaster_summary', {})
    return f"""
- **Disaster Type:** {disaster_summary.get('type', 'Unknown').title()}
- **Severity Level:** {disaster_summary.get('severity', 'Unknown').title()}
- **Affected Population:** {disaster_summary.get('population_affected', 0):,}
- **Location:** {disaster_summary.get('coordinates', {}).get('lat', 'N/A')}, {disaster_summary.get('coordinates', {}).get('lng', 'N/A')}
"""

def generate_markdown_analysis(report_data: Dict[str, Any]) -> str:
    """Generate markdown analysis section."""
    analysis = report_data.get('analysis_results', {})
    return f"""
- **Vision Confidence:** {(analysis.get('vision_confidence', 0) * 100):.1f}%
- **Logistics Confidence:** {(analysis.get('logistics_confidence', 0) * 100):.1f}%
- **Overall Confidence:** {(analysis.get('overall_confidence', 0) * 100):.1f}%
"""

def generate_markdown_resources(report_data: Dict[str, Any]) -> str:
    """Generate markdown resources section."""
    resources = report_data.get('resource_allocation', {})
    if not resources:
        return "No resource allocation data available."
    
    resource_list = ""
    for resource_type, details in resources.items():
        if isinstance(details, dict):
            units = details.get('units', 'N/A')
            resource_type_name = details.get('type', resource_type)
            priority = details.get('priority', 'medium')
            eta = details.get('eta', 'TBD')
            
            resource_list += f"- **{resource_type.title()}:** {units} {resource_type_name} (Priority: {priority}, ETA: {eta})\n"
    
    return resource_list

def generate_markdown_timeline(report_data: Dict[str, Any]) -> str:
    """Generate markdown timeline section."""
    timeline = report_data.get('timeline', {})
    if not timeline:
        return "No timeline data available."
    
    timeline_list = ""
    for phase, description in timeline.items():
        timeline_list += f"- **{phase.replace('_', ' ').title()}:** {description}\n"
    
    return timeline_list

def generate_markdown_communications(report_data: Dict[str, Any]) -> str:
    """Generate markdown communications section."""
    communications = report_data.get('communications', {})
    if not communications:
        return "No communications data available."
    
    return f"""
### Public Alert
{communications.get('public_alert', 'No alert generated')}

### SMS Alert
{communications.get('sms_alert', 'No SMS alert')}
"""

def generate_markdown_metrics(report_data: Dict[str, Any]) -> str:
    """Generate markdown metrics section."""
    metrics = report_data.get('processing_metrics', {})
    audit = report_data.get('decision_audit', {})
    
    return f"""
- **Total Processing Time:** {metrics.get('total_time', 0):.2f}s
- **Agents Involved:** {len(metrics.get('agents_involved', []))}
- **Audit Status:** {audit.get('status', 'Unknown')}
- **Decision Rationale:** {audit.get('rationale', 'No rationale provided')}
"""