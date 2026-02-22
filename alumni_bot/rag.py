"""
RAG (Retrieval-Augmented Generation) handler for alumni queries
Supports natural language understanding with smart keyword extraction
"""
from typing import List, Dict, Any, Optional
import re

class RAGHandler:
    """
    Advanced RAG Handler for processing natural language queries
    and retrieving relevant alumni from MongoDB
    """
    
    def __init__(self, db_handler):
        """Initialize RAG handler with database connection"""
        self.db = db_handler
        
        # Common company names
        self.known_companies = ["zoho", "tcs", "infosys", "wipro", "cognizant", "accenture", 
                               "google", "microsoft", "amazon", "meta", "apple", "ibm"]
        
        # Common domains
        self.known_domains = ["ai engineer", "data scientist", "software engineer", "ml engineer", 
                             "data engineer", "devops", "frontend developer", "backend developer", 
                             "full stack", "qa engineer", "android", "ios"]
        
        # Common departments
        self.known_departments = ["cse", "ece", "mechanical", "civil", "electrical", "it"]

    def parse_natural_language(self, user_query: str) -> Dict[str, Any]:
        """
        Parse natural language query intelligently
        Returns search strategy with multiple possible fields
        """
        query_lower = user_query.lower().strip()
        result = {"type": "general", "queries": {}, "is_ambiguous": False}
        
        # Check for department
        for dept in self.known_departments:
            if dept in query_lower:
                result["queries"]["department"] = dept.upper()
        
        # Check for batch/year
        year_match = re.search(r'\b(20\d{2})\b', query_lower)
        if year_match or any(kw in query_lower for kw in ["batch", "year", "graduated"]):
            if year_match:
                result["queries"]["batch"] = year_match.group(1)
        
        # Check for company
        for company in self.known_companies:
            if company in query_lower:
                result["queries"]["company"] = company
                break
        
        # Check for domain/role
        for domain in self.known_domains:
            if domain in query_lower:
                result["queries"]["domain"] = domain
                break
        
        # Check for email
        email_match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', query_lower)
        if email_match or "email" in query_lower:
            if email_match:
                result["queries"]["email"] = email_match.group(0)
        
        # Check for name (extract potential names)
        name = None
        # Try explicit patterns first (e.g., 'email of <name>', 'what is the email of <name>')
        explicit_name_patterns = [r'email of (.+)$', r'email for (.+)$', r'what is the email of (.+)$',
                                  r'what is the email for (.+)$', r'who is (.+)$', r'give the email of (.+)$']
        for pat in explicit_name_patterns:
            m = re.search(pat, query_lower)
            if m:
                name = m.group(1).strip()
                break

        # If explicit patterns didn't match, look for 'of <name>' at end
        if not name:
            m = re.search(r'of\s+([A-Za-z .]+)$', query_lower)
            if m:
                name = m.group(1).strip()

        # Fallback: extract capitalized name fragments from original query
        if not name:
            name_patterns = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', user_query)
            if name_patterns:
                filtered = [p for p in name_patterns if p.lower() not in ("what", "who", "give", "show", "list", "find")]
                if filtered:
                    name = " ".join(filtered)

        # Normalize and clean name (remove trailing punctuation and extra dots)
        if name:
            name = name.rstrip('?.!')
            # Replace dots in initials with spaces (A.S. -> A S)
            name = re.sub(r'\.', ' ', name)
            name = re.sub(r'\s{2,}', ' ', name).strip()
            result["queries"]["name"] = name
        
        # If multiple criteria found, it's potentially ambiguous
        if len(result["queries"]) > 1:
            result["is_ambiguous"] = True
        
        return result

    def search_alumni(self, user_query: str) -> List[Dict[str, Any]]:
        """
        Search alumni based on natural language query
        Tries multiple strategies to find the best match
        """
        parsed = self.parse_natural_language(user_query)
        queries = parsed.get("queries", {})
        
        if not queries:
            return []
        
        results = []
        
        # Priority: Try specific searches first
        if "department" in queries:
            results = self.db.search_by_department(queries["department"])
            # If found with department, narrow by other criteria
            if results and "batch" in queries:
                results = [a for a in results if str(a.get("batch")) == queries["batch"]]
            if results and "domain" in queries:
                results = [a for a in results if queries["domain"].lower() in str(a.get("domain", "")).lower()]
            if results and "company" in queries:
                results = [a for a in results if queries["company"].lower() in str(a.get("company", "")).lower()]
            return self._deduplicate_alumni(results)
        
        # Try batch search
        if "batch" in queries:
            results = self.db.search_by_batch(queries["batch"])
            if results and "company" in queries:
                results = [a for a in results if queries["company"].lower() in str(a.get("company", "")).lower()]
            if results and "domain" in queries:
                results = [a for a in results if queries["domain"].lower() in str(a.get("domain", "")).lower()]
            return self._deduplicate_alumni(results)
        
        # Try company search
        if "company" in queries:
            results = self.db.search_by_company(queries["company"])
            if results and "domain" in queries:
                results = [a for a in results if queries["domain"].lower() in str(a.get("domain", "")).lower()]
            return self._deduplicate_alumni(results)
        
        # Try domain search
        if "domain" in queries:
            results = self.db.search_by_domain(queries["domain"])
            return self._deduplicate_alumni(results)
        
        # Try email search
        if "email" in queries:
            results = self.db.search_by_email(queries["email"])
            return self._deduplicate_alumni(results)
        
        # Try name search
        if "name" in queries:
            results = self.db.search_by_name(queries["name"])
            return self._deduplicate_alumni(results)
        
        return []

    def _deduplicate_alumni(self, alumni_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Remove duplicate alumni records based on email or name
        Keeps only the first occurrence
        """
        seen = set()
        unique_alumni = []
        
        for alumnus in alumni_list:
            # Use email as primary unique identifier, fallback to name
            unique_key = alumnus.get('email') or alumnus.get('name')
            
            if unique_key and unique_key not in seen:
                seen.add(unique_key)
                unique_alumni.append(alumnus)
            elif not unique_key:
                # If no email or name, add it anyway
                unique_alumni.append(alumnus)
        
        return unique_alumni

    def format_alumni_response(self, alumni: List[Dict[str, Any]]) -> str:
        """
        Format alumni data for Discord response
        Clean, structured output with only available fields
        """
        if not alumni:
            return "No alumni found for the given query."

        if len(alumni) == 1:
            return self._format_single_alumni(alumni[0])
        else:
            return self._format_multiple_alumni(alumni)

    def _format_single_alumni(self, alumnus: Dict[str, Any]) -> str:
        """Format single alumni record"""
        response = "```\n"
        response += "=" * 50 + "\n"
        
        # Add all available fields
        if alumnus.get('name'):
            response += f"📌 Name: {alumnus.get('name')}\n"
        if alumnus.get('batch'):
            response += f"📅 Batch: {alumnus.get('batch')}\n"
        if alumnus.get('department'):
            response += f"🏫 Department: {alumnus.get('department')}\n"
        if alumnus.get('domain'):
            response += f"💼 Domain: {alumnus.get('domain')}\n"
        if alumnus.get('company'):
            response += f"🏢 Company: {alumnus.get('company')}\n"
        if alumnus.get('email'):
            response += f"📧 Email: {alumnus.get('email')}\n"
        if alumnus.get('linkedin'):
            response += f"🔗 LinkedIn: {alumnus.get('linkedin')}\n"
        
        response += "=" * 50 + "\n"
        response += "```"
        return response

    def _format_multiple_alumni(self, alumni_list: List[Dict[str, Any]]) -> str:
        """Format multiple alumni records as clean list"""
        response = f"📊 Found **{len(alumni_list)}** alumni:\n\n"
        response += "```\n"
        
        for i, alumnus in enumerate(alumni_list, 1):
            name = alumnus.get('name', 'N/A')
            batch = alumnus.get('batch', 'N/A')
            dept = alumnus.get('department', 'N/A')
            domain = alumnus.get('domain', 'N/A')
            company = alumnus.get('company', 'N/A')
            
            response += f"{i}. {name}\n"
            response += f"   Batch: {batch} | Dept: {dept}\n"
            response += f"   Domain: {domain} | Company: {company}\n\n"
        
        response += "```"
        return response
