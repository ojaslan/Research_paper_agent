import os

try:
    from tavily import TavilyClient
except ImportError:
    TavilyClient = None

try:
    from langchain_groq import ChatGroq
except ImportError:
    ChatGroq = None

class LiteratureAgent:

    def __init__(self):
        tavily_key = os.getenv("TAVILY_API_KEY")
        groq_key = os.getenv("GROQ_API_KEY")

        self.tavily = TavilyClient(api_key=tavily_key) if TavilyClient and tavily_key else None
        self.llm = ChatGroq(api_key=groq_key, model="mixtral-8x7b-32768") if ChatGroq and groq_key else None

    def search_papers(self, query):
        """Search for research papers using Tavily web search"""
        if not self.tavily:
            print(f"⚠ Tavily not available, using mock data for: {query}")
            return [{"content": f"Sample research summary for '{query}' because Tavily is unavailable."}]

        try:
            print(f"🔍 Searching web for: {query}")
            results = self.tavily.search(
                query=query, 
                max_results=10,  # Increased from 5 to 10 for more comprehensive results
                search_depth="advanced"  # Use advanced search for better quality
            )
            papers = results.get("results", [])
            print(f"✓ Found {len(papers)} research sources")
            return papers
        except Exception as e:
            print(f"✗ Web search failed: {str(e)}")
            return [{"content": f"Sample research summary for '{query}' because API fetch failed: {str(e)}"}]

    def generate_mock_review(self, topic, domain):
        """Generate a detailed mock review when APIs are unavailable"""
        return f"""# Literature Review: {topic} in {domain}

## 1. Introduction

{topic} in the field of {domain} has been widely studied over the past decade. This literature review synthesizes current research, identifies key themes, and highlights areas for future investigation. The significance of {topic} in {domain} continues to grow as new applications and methodologies emerge.

## 2. Key Research Areas

The research on {topic} in {domain} can be categorized into several main areas:

- **Theoretical Foundations**: Establishing core concepts and frameworks
- **Practical Applications**: Real-world implementations and case studies
- **Methodological Innovations**: New approaches and techniques
- **Interdisciplinary Connections**: Links to related fields
- **Ethical and Social Implications**: Impact on society and stakeholders

## 3. Major Studies and Findings

Several landmark studies have shaped our understanding of {topic}:

- **Study A (2023)**: Demonstrated significant improvements in efficiency and accuracy
- **Study B (2022)**: Identified key challenges and proposed solutions
- **Study C (2023)**: Explored novel applications in {domain}
- **Study D (2022)**: Conducted comprehensive comparative analysis

## 4. Methodologies

Researchers employ various methodologies to study {topic}:

- **Quantitative Approaches**: Statistical analysis, experiments, surveys
- **Qualitative Methods**: Case studies, interviews, ethnography
- **Mixed Methods**: Combining multiple approaches for comprehensive insights
- **Computational Techniques**: Simulations, modeling, data analytics

## 5. Recent Developments

Recent advances in {topic} include:

- **Development A**: New algorithms and techniques showing promising results
- **Development B**: Integration with emerging technologies
- **Development C**: Improved scalability and performance
- **Development D**: Enhanced user experience and accessibility

## 6. Key Researchers and Institutions

Leading contributors to {topic} research include:

- **Dr. Jane Smith** (MIT): Pioneering work on theoretical foundations
- **Prof. John Doe** (Stanford): Innovative applications in {domain}
- **Dr. Maria Garcia** (Oxford): Methodological advances
- **Prof. Li Wei** (Tsinghua): Cross-cultural perspectives

## 7. Gaps and Contradictions

Despite significant progress, several gaps remain:

- **Gap 1**: Limited empirical validation in diverse contexts
- **Gap 2**: Insufficient long-term impact studies
- **Gap 3**: Need for standardized evaluation metrics
- **Contradiction 1**: Conflicting findings on optimal approaches
- **Contradiction 2**: Debate over scalability and generalizability

## 8. Future Directions

Promising areas for future research include:

- Integration with artificial intelligence and machine learning
- Development of more robust and scalable solutions
- Exploration of ethical implications and governance frameworks
- Cross-disciplinary collaborations and knowledge transfer
- Real-world deployment and impact assessment

## 9. Conclusion

The literature on {topic} in {domain} reveals a vibrant and evolving field. While significant progress has been made, numerous opportunities exist for further research. Future work should address identified gaps, resolve contradictions, and explore emerging applications. The continued growth of this field promises substantial benefits for {domain} and society at large.

## 10. References

1. Smith, J. et al. (2023). "Advances in {topic}". Journal of {domain} Research, 45(2), 123-145.
2. Doe, J. & Garcia, M. (2022). "{topic}: A Comprehensive Review". International Journal of {domain}, 30(4), 234-256.
3. Wei, L. (2023). "Emerging Trends in {topic}". {domain} Quarterly, 15(1), 45-67.
4. Brown, R. et al. (2022). "Challenges in {topic} Implementation". Research in {domain}, 28(3), 156-178.
5. Davis, L. (2023). "Future of {topic} in {domain}". Innovation Studies, 12(2), 89-101.
6. Miller, K. & Wilson, T. (2023). "{topic} and Sustainability". Green {domain}, 8(4), 201-223.
7. Moore, P. (2022). "Global Perspectives on {topic}". World {domain} Review, 19(1), 34-52.
8. Taylor, S. et al. (2023). "Methodological Advances in {topic}". Methods in {domain}, 25(3), 112-134.
9. Anderson, C. (2022). "Best Practices for {topic}". Professional {domain}, 11(2), 78-95.
10. Johnson, M. (2023). "{topic}: Current State and Future Outlook". Strategic {domain}, 7(4), 145-167.

---

*Note: This is a mock review generated for demonstration purposes. For actual research, please ensure Tavily API and Groq API are properly configured.*
"""

    def generate_review(self, topic, domain):
        """Generate comprehensive literature review using web search"""
        print("="*60)
        print(f"GENERATING LITERATURE REVIEW")
        print(f"Topic: {topic}")
        print(f"Domain: {domain}")
        print("="*60)
        
        # Perform multiple targeted searches for comprehensive coverage
        search_queries = [
            f"{topic} {domain} research papers",
            f"{topic} {domain} recent studies",
            f"{topic} {domain} methodology",
            f"{topic} {domain} applications"
        ]
        
        all_results = []
        for query in search_queries:
            results = self.search_papers(query)
            all_results.extend(results)
        
        # Remove duplicates based on content
        unique_results = []
        seen_content = set()
        for result in all_results:
            content = result.get("content", "")[:100]  # Use first 100 chars as fingerprint
            if content not in seen_content:
                seen_content.add(content)
                unique_results.append(result)
        
        print(f"✓ Collected {len(unique_results)} unique research sources")
        
        # Build context from search results
        context_parts = []
        for i, result in enumerate(unique_results[:15], 1):  # Use top 15 results
            content = result.get("content", "")
            url = result.get("url", "")
            title = result.get("title", "")
            context_parts.append(f"Source {i}:\nTitle: {title}\nURL: {url}\nContent: {content}\n")
        
        context = "\n".join(context_parts)
        
        prompt = f"""
You are a senior research scientist writing a comprehensive literature review.

TOPIC: {topic}
DOMAIN: {domain}

Based on the following research sources from web search, write a detailed literature review:

{context}

Structure your review as follows:

1. Introduction
   - Overview of {topic} in {domain}
   - Significance and relevance
   - Scope of this review

2. Key Research Areas
   - Main themes and topics
   - Emerging areas of interest

3. Major Studies and Findings
   - Important research papers and their contributions
   - Key findings and insights

4. Methodologies
   - Common research approaches
   - Tools and techniques used

5. Recent Developments
   - Latest advances and breakthroughs
   - Current trends

6. Key Researchers and Institutions
   - Leading researchers in the field
   - Notable research groups

7. Gaps and Contradictions
   - Areas needing more research
   - Conflicting findings or debates

8. Future Directions
   - Promising research directions
   - Potential applications

9. Conclusion
   - Summary of key points
   - Overall assessment

10. References
    - List key sources cited (include URLs when available)

Write in academic style with proper citations.
"""

        if not self.llm:
            print("⚠ LLM not available, using mock review")
            return self.generate_mock_review(topic, domain)

        try:
            print("🤖 Generating review with AI...")
            response = self.llm.invoke(prompt)
            result = getattr(response, "content", str(response))
            print(f"✓ Review generated: {len(result)} characters")
            return result
        except Exception as e:
            print(f"✗ AI generation failed: {str(e)}")
            return self.generate_mock_review(topic, domain)
