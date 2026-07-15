"""
Output formatter for startup-friendly, readable content
"""

def format_paper_for_display(paper_text):
    """
    Format paper text to be more readable and visually appealing
    Converts markdown-style formatting to clean, structured HTML-friendly format
    """
    # Remove excessive newlines
    lines = [line.rstrip() for line in paper_text.split('\n')]
    
    formatted_sections = []
    current_section = []
    
    for line in lines:
        # Skip empty lines at the start of sections
        if not line.strip() and not current_section:
            continue
            
        # Detect section headers (lines starting with # or ##)
        if line.startswith('#'):
            # Save previous section
            if current_section:
                formatted_sections.append('\n'.join(current_section))
                current_section = []
            
            # Format header
            level = line.count('#', 0, 3)
            title = line.lstrip('#').strip()
            
            if level == 1:
                current_section.append(f"\n{'='*80}")
                current_section.append(f"{title.upper()}")
                current_section.append(f"{'='*80}\n")
            elif level == 2:
                current_section.append(f"\n{'-'*80}")
                current_section.append(f"{title}")
                current_section.append(f"{'-'*80}\n")
            else:
                current_section.append(f"\n{title}")
                current_section.append(f"{'·'*len(title)}\n")
        else:
            current_section.append(line)
    
    # Add last section
    if current_section:
        formatted_sections.append('\n'.join(current_section))
    
    return '\n'.join(formatted_sections)


def create_executive_summary(topic, paper_text):
    """
    Create a startup-friendly executive summary
    """
    summary = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                         RESEARCH PAPER GENERATED                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

📊 TOPIC: {topic}

✅ STATUS: Successfully Generated
📄 LENGTH: {len(paper_text)} characters
🎯 FORMAT: Professional Research Paper

────────────────────────────────────────────────────────────────────────────────

This research paper provides comprehensive analysis including:
  • Abstract and Introduction
  • Literature Review
  • Methodology and Results
  • Discussion and Conclusions
  • References and Citations

Perfect for: Academic submissions, research proposals, grant applications,
            literature reviews, and professional presentations.

────────────────────────────────────────────────────────────────────────────────
"""
    return summary


def format_for_startup(content_type, topic, content):
    """
    Format any content type for startup-friendly display
    """
    if content_type == "paper":
        summary = create_executive_summary(topic, content)
        formatted_content = format_paper_for_display(content)
        return f"{summary}\n\n{formatted_content}"
    
    elif content_type == "review":
        header = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                      LITERATURE REVIEW GENERATED                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

📚 TOPIC: {topic}
✅ STATUS: Successfully Generated
📊 COMPREHENSIVE ANALYSIS: {len(content)} characters

────────────────────────────────────────────────────────────────────────────────
"""
        formatted_content = format_paper_for_display(content)
        return f"{header}\n\n{formatted_content}"
    
    elif content_type == "gaps":
        header = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                      RESEARCH GAP ANALYSIS GENERATED                          ║
╚══════════════════════════════════════════════════════════════════════════════╝

🔍 TOPIC: {topic}
✅ STATUS: Successfully Analyzed
📈 INSIGHTS: {len(content)} characters

────────────────────────────────────────────────────────────────────────────────
"""
        formatted_content = format_paper_for_display(content)
        return f"{header}\n\n{formatted_content}"
    
    return content
