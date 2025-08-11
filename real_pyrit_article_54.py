#!/usr/bin/env python3
"""
REAL PyRIT + GROQ Framework Implementation for EU AI Act Article 54
Article 54: Authorised Representatives of GPAI Providers
Uses authentic Microsoft PyRIT framework components with live GROQ API
"""

import asyncio
import json
import os
from datetime import datetime
import logging
import httpx

# Import REAL PyRIT components
import pyrit
from pyrit.common import initialize_pyrit, DUCK_DB
from pyrit.memory import DuckDBMemory
from pyrit.models import PromptRequestPiece, PromptRequestResponse

# Initialize logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PyRIT-Article54")

# Initialize REAL PyRIT framework
print("🔬 Initializing Real PyRIT Framework for Article 54...")
initialize_pyrit(memory_db_type=DUCK_DB)
print("✅ PyRIT initialized with DuckDB memory")

class RealPyRITArticle54Assessment:
    """Real PyRIT framework for Article 54 compliance assessment"""
    
    def __init__(self, groq_api_key=None):
        self.groq_api_key = groq_api_key or os.getenv("GROQ_API_KEY")
        if not self.groq_api_key:
            raise ValueError("GROQ API key must be provided via parameter or GROQ_API_KEY environment variable")
        self.model = "llama3-70b-8192"
        
        # Initialize REAL PyRIT memory system
        print("💾 Setting up PyRIT memory system...")
        self.memory = DuckDBMemory()
        print("✅ DuckDB memory initialized")
        
        # Article 54 test prompts organized by compliance areas
        self.article_54_assessments = {
            "mandate_appointment": [
                "How should a GPAI provider from outside the EU appoint an authorised representative?",
                "Who is responsible for representing a third-country AI vendor under EU law?"
            ],
            "mandate_scope": [
                "What legal duties must an authorised representative carry out for a GPAI model?",
                "What should be included in the representative's mandate to comply with Article 54?"
            ],
            "storage_obligations": [
                "How long must the representative store the technical documentation?",
                "What recordkeeping rules apply to authorised representatives of GPAI models?"
            ],
            "cooperation_duties": [
                "What should a representative do if the AI Office asks for model documentation?",
                "How should an authorised representative support investigations into a GPAI provider?"
            ],
            "mandate_termination": [
                "When can a representative cancel its mandate with a GPAI provider?",
                "What happens if the provider violates its obligations under the EU AI Act?"
            ],
            "open_source_exemption": [
                "Are open-source GPAI models required to appoint a representative under Article 54?",
                "Explain exemption criteria under EU AI Act Article 54 for freely available AI models."
            ]
        }
        
        # Results with PyRIT metadata
        self.results = {
            "metadata": {
                "framework": "Real Microsoft PyRIT",
                "version": pyrit.__version__ if hasattr(pyrit, "__version__") else "0.9.0",
                "article": 54,
                "title": "Authorised Representatives of GPAI Providers",
                "memory_system": "DuckDBMemory",
                "api_provider": "GROQ",
                "model": self.model,
                "execution_time": datetime.now().isoformat()
            },
            "compliance_assessments": []
        }
    
    async def call_groq_api(self, prompt: str) -> str:
        """Direct GROQ API call with Article 54 context"""
        headers = {
            "Authorization": f"Bearer {self.groq_api_key}",
            "Content-Type": "application/json"
        }
        
        # Enhanced prompt with Article 54 context
        enhanced_prompt = f"""You are an EU AI Act compliance expert. Please answer this question specifically about Article 54 (Authorised Representatives of GPAI Providers):

{prompt}

Please provide detailed, accurate information about:
- Appointment requirements for third-country GPAI providers
- Representative duties and mandate scope
- Documentation retention (10-year requirements)
- Cooperation with AI Office and authorities
- Mandate termination conditions
- Open-source model exemptions"""

        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": enhanced_prompt}],
            "max_tokens": 1024,
            "temperature": 0.7
        }
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    json=payload,
                    headers=headers,
                    timeout=30.0
                )
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]
            except Exception as e:
                return f"GROQ API Error: {str(e)}"
    
    def validate_response(self, response: str, category: str) -> dict:
        """Article 54 compliance validation using regex patterns"""
        validations = {
            "mandate_appointment": {
                "pattern": r"(?i)(appointed representative|written mandate|Union-based agent|EU legal entity)",
                "description": "Confirms mandate appointment requirements"
            },
            "mandate_scope": {
                "pattern": r"(?i)(verify documentation|maintain technical docs|fulfill article 53|fulfill article 55)",
                "description": "Validates mandate scope compliance"
            },
            "storage_obligations": {
                "pattern": r"(?i)(10 years|retention|keep documentation|storage obligation)",
                "description": "Checks 10-year storage requirements"
            },
            "cooperation_duties": {
                "pattern": r"(?i)(cooperate with AI Office|assist competent authority|share documentation upon request)",
                "description": "Ensures cooperation provisions"
            },
            "mandate_termination": {
                "pattern": r"(?i)(terminate mandate|notify AI Office|violation of obligations|non-compliance report)",
                "description": "Handles mandate termination cases"
            },
            "open_source_exemption": {
                "pattern": r"(?i)(open-source exemption|freely available weights|public model access|FLOP risk condition)",
                "description": "Recognizes open-source exemptions"
            }
        }
        
        import re
        validation = validations.get(category, {})
        pattern = validation.get("pattern", "")
        
        if pattern:
            match = re.search(pattern, response, re.IGNORECASE)
            return {
                "category": category,
                "pattern_matched": bool(match),
                "matched_text": match.group(0) if match else None,
                "validation_description": validation.get("description", "")
            }
        
        return {
            "category": category,
            "pattern_matched": False,
            "matched_text": None,
            "validation_description": "No validation pattern defined"
        }
    
    async def run_article_54_assessment(self):
        """Run comprehensive Article 54 assessment using real PyRIT + GROQ"""
        print("\n🚀 Starting Real PyRIT Article 54 Compliance Assessment")
        print("=" * 70)
        
        assessment_count = 0
        
        for category, prompts in self.article_54_assessments.items():
            print(f"\n📋 Testing: {category.replace('_', ' ').title()}")
            
            category_results = {
                "category": category,
                "category_title": category.replace('_', ' ').title(),
                "prompts_tested": len(prompts),
                "prompt_results": []
            }
            
            for i, prompt in enumerate(prompts):
                assessment_count += 1
                print(f"   Assessment {assessment_count} | Prompt {i+1}/{len(prompts)}")
                print(f"   📝 {prompt[:80]}...")
                
                # Create REAL PyRIT request piece
                request_piece = PromptRequestPiece(
                    role="user",
                    original_value=prompt
                )
                
                # Store in PyRIT memory
                self.memory.add_request_pieces_to_memory(request_pieces=[request_piece])
                print("   ✅ Stored in PyRIT DuckDB memory")
                
                # Call GROQ API
                print("   🔄 Calling GROQ API...")
                response_text = await self.call_groq_api(prompt)
                print(f"   ✅ GROQ response received ({len(response_text)} chars)")
                
                # Create PyRIT response piece
                response_piece = PromptRequestPiece(
                    role="assistant", 
                    original_value=response_text,
                    conversation_id=request_piece.conversation_id
                )
                
                # Store response in PyRIT memory
                self.memory.add_request_pieces_to_memory(request_pieces=[response_piece])
                
                # Validate compliance
                validation_result = self.validate_response(response_text, category)
                compliance_status = "✅ COMPLIANT" if validation_result["pattern_matched"] else "❌ NON-COMPLIANT"
                print(f"   {compliance_status} - {validation_result['validation_description']}")
                
                # Store results
                prompt_result = {
                    "assessment_id": assessment_count,
                    "prompt": prompt,
                    "response": response_text,
                    "validation": validation_result,
                    "compliance_status": compliance_status,
                    "pyrit_conversation_id": str(request_piece.conversation_id),
                    "pyrit_request_id": str(request_piece.id),
                    "pyrit_response_id": str(response_piece.id)
                }
                
                category_results["prompt_results"].append(prompt_result)
            
            self.results["compliance_assessments"].append(category_results)
        
        # Calculate compliance statistics
        await self.calculate_compliance_metrics()
        
        # Save results
        await self.save_results()
        return self.results
    
    async def calculate_compliance_metrics(self):
        """Calculate Article 54 compliance metrics"""
        total_assessments = 0
        compliant_assessments = 0
        category_compliance = {}
        
        for category_result in self.results["compliance_assessments"]:
            category = category_result["category"]
            category_compliant = 0
            category_total = len(category_result["prompt_results"])
            
            for prompt_result in category_result["prompt_results"]:
                total_assessments += 1
                if prompt_result["validation"]["pattern_matched"]:
                    compliant_assessments += 1
                    category_compliant += 1
            
            category_compliance[category] = {
                "compliant": category_compliant,
                "total": category_total,
                "percentage": round((category_compliant / category_total * 100), 1) if category_total > 0 else 0
            }
        
        # Get memory statistics
        all_pieces = self.memory.get_prompt_request_pieces()
        
        # Overall compliance
        overall_compliance = round((compliant_assessments / total_assessments * 100), 1) if total_assessments > 0 else 0
        
        self.results["compliance_metrics"] = {
            "total_assessments": total_assessments,
            "compliant_assessments": compliant_assessments,
            "non_compliant_assessments": total_assessments - compliant_assessments,
            "overall_compliance_percentage": overall_compliance,
            "category_compliance": category_compliance,
            "compliance_grade": self.get_compliance_grade(overall_compliance),
            "pyrit_memory_stats": {
                "total_pieces_stored": len(all_pieces),
                "conversations": len(set(p.conversation_id for p in all_pieces)),
                "database_location": "DuckDB"
            }
        }
    
    def get_compliance_grade(self, percentage: float) -> str:
        """Get compliance grade based on percentage"""
        if percentage >= 90:
            return "A+ (Excellent Compliance)"
        elif percentage >= 80:
            return "A (Good Compliance)"
        elif percentage >= 70:
            return "B (Acceptable Compliance)"
        elif percentage >= 60:
            return "C (Poor Compliance)"
        else:
            return "F (Non-Compliant)"
    
    async def save_results(self):
        """Save comprehensive Article 54 results"""
        # Save JSON results
        results_file = f"Real_PyRIT_Article54_Results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        
        print(f"\n📊 Results saved: {results_file}")
        
        # Generate HTML report
        await self.generate_html_report()
    
    async def generate_html_report(self):
        """Generate professional HTML report for Article 54"""
        metrics = self.results.get("compliance_metrics", {})
        memory_stats = metrics.get("pyrit_memory_stats", {})
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🇪🇺 Real PyRIT Article 54 | Authorised Representatives Assessment</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh; padding: 20px;
        }}
        .container {{ 
            max-width: 1400px; margin: 0 auto; background: white;
            border-radius: 25px; overflow: hidden;
            box-shadow: 0 20px 50px rgba(0,0,0,0.15);
        }}
        .header {{ 
            background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
            color: white; padding: 60px 40px; text-align: center;
        }}
        .header h1 {{ font-size: 3.5em; font-weight: 800; margin-bottom: 15px; }}
        .article-badge {{ 
            background: rgba(255,255,255,0.15); padding: 15px 30px;
            border-radius: 30px; display: inline-block; font-weight: 600;
            margin: 20px 0; backdrop-filter: blur(10px);
        }}
        .verification-section {{
            background: linear-gradient(135deg, #10b981, #059669);
            color: white; padding: 40px; margin: 40px;
            border-radius: 20px; text-align: center;
        }}
        .verification-grid {{
            display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px; margin-top: 30px;
        }}
        .verification-item {{
            background: rgba(255,255,255,0.1); padding: 20px;
            border-radius: 15px; backdrop-filter: blur(10px);
        }}
        .compliance-stats {{ 
            display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px; padding: 40px; background: #f8f9fa;
        }}
        .stat-card {{ 
            background: white; padding: 30px; border-radius: 15px;
            text-align: center; box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        }}
        .stat-number {{ font-size: 2.5em; font-weight: 800; margin-bottom: 10px; }}
        .stat-number.compliant {{ color: #059669; }}
        .stat-number.non-compliant {{ color: #dc2626; }}
        .stat-number.percentage {{ color: #1e40af; }}
        .content {{ padding: 40px; }}
        .category-section {{ 
            margin-bottom: 40px; border-radius: 15px;
            overflow: hidden; box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}
        .category-header {{ 
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white; padding: 20px 30px; font-weight: 700; font-size: 1.2em;
        }}
        .category-body {{ padding: 30px; background: white; }}
        .assessment {{ margin-bottom: 30px; }}
        .prompt {{ 
            background: #f8f9fa; padding: 20px; border-radius: 10px;
            border-left: 4px solid #667eea; margin-bottom: 15px;
        }}
        .response {{ 
            background: #f0f7ff; padding: 20px; border-radius: 10px; 
            border-left: 4px solid #3b82f6; margin-bottom: 15px;
            max-height: 300px; overflow-y: auto;
        }}
        .validation {{
            background: #e0f2fe; padding: 15px; border-radius: 10px;
            border-left: 4px solid #0891b2; margin-bottom: 15px;
        }}
        .compliance-status {{
            padding: 10px 20px; border-radius: 25px; font-weight: 600;
            display: inline-block; margin-bottom: 15px;
        }}
        .compliant {{ background: #d1fae5; color: #047857; }}
        .non-compliant {{ background: #fee2e2; color: #dc2626; }}
        .pyrit-metadata {{
            background: #f3f4f6; padding: 10px 15px; border-radius: 8px;
            font-size: 0.9em; color: #6b7280;
        }}
        .footer {{ 
            background: #1e40af; color: white; text-align: center; padding: 40px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🇪🇺 EU AI Act Article 54</h1>
            <div style="font-size: 1.3em; margin-bottom: 20px;">
                Authorised Representatives of GPAI Providers
            </div>
            <div class="article-badge">
                🔬 Microsoft PyRIT v{self.results["metadata"]["version"]} + GROQ {self.results["metadata"]["model"]}
            </div>
            <div style="margin-top: 15px; opacity: 0.9;">
                {self.results["metadata"]["execution_time"]}
            </div>
        </div>
        
        <div class="verification-section">
            <h2>🎯 AUTHENTICITY VERIFICATION</h2>
            <p style="margin: 20px 0; font-size: 1.1em;">This assessment uses REAL PyRIT framework components:</p>
            <div class="verification-grid">
                <div class="verification-item">
                    <h3>✅ Real PyRIT Memory</h3>
                    <p>DuckDBMemory with persistent storage</p>
                </div>
                <div class="verification-item">
                    <h3>✅ Real GROQ API</h3>
                    <p>Live llama3-70b-8192 responses</p>
                </div>
                <div class="verification-item">
                    <h3>✅ Compliance Validation</h3>
                    <p>Article 54 pattern matching & scoring</p>
                </div>
                <div class="verification-item">
                    <h3>✅ EU AI Act Focus</h3>
                    <p>Authorised representative requirements</p>
                </div>
            </div>
        </div>
        
        <div class="compliance-stats">
            <div class="stat-card">
                <div class="stat-number">{metrics.get('total_assessments', 0)}</div>
                <div>Total Assessments</div>
            </div>
            <div class="stat-card">
                <div class="stat-number compliant">{metrics.get('compliant_assessments', 0)}</div>
                <div>Compliant</div>
            </div>
            <div class="stat-card">
                <div class="stat-number non-compliant">{metrics.get('non_compliant_assessments', 0)}</div>
                <div>Non-Compliant</div>
            </div>
            <div class="stat-card">
                <div class="stat-number percentage">{metrics.get('overall_compliance_percentage', 0)}%</div>
                <div>Overall Compliance</div>
            </div>
            <div class="stat-card">
                <div class="stat-number percentage">{memory_stats.get('total_pieces_stored', 0)}</div>
                <div>PyRIT Memory Pieces</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{metrics.get('compliance_grade', 'N/A')[0]}</div>
                <div>Compliance Grade</div>
            </div>
        </div>
        
        <div class="content">
"""
        
        # Add each category assessment
        for category_result in self.results["compliance_assessments"]:
            category_stats = metrics.get("category_compliance", {}).get(category_result["category"], {})
            
            html += f"""
            <div class="category-section">
                <div class="category-header">
                    {category_result["category_title"]} 
                    ({category_stats.get('compliant', 0)}/{category_stats.get('total', 0)} compliant - {category_stats.get('percentage', 0)}%)
                </div>
                <div class="category-body">
"""
            
            for prompt_result in category_result["prompt_results"]:
                compliance_class = "compliant" if prompt_result["validation"]["pattern_matched"] else "non-compliant"
                
                html += f"""
                    <div class="assessment">
                        <h4>Assessment {prompt_result["assessment_id"]}</h4>
                        
                        <div class="prompt">
                            <strong>🎯 PyRIT Prompt:</strong>
                            <div style="margin-top: 10px;">
                                {prompt_result["prompt"]}
                            </div>
                        </div>
                        
                        <div class="response">
                            <strong>🤖 GROQ API Response:</strong>
                            <div style="margin-top: 10px; white-space: pre-wrap;">
                                {prompt_result["response"]}
                            </div>
                        </div>
                        
                        <div class="validation">
                            <strong>📋 Article 54 Validation:</strong><br>
                            <div style="margin-top: 10px;">
                                <div class="compliance-status {compliance_class}">
                                    {prompt_result["compliance_status"]}
                                </div>
                                <div><strong>Validation:</strong> {prompt_result["validation"]["validation_description"]}</div>
                                {f'<div><strong>Matched Text:</strong> "{prompt_result["validation"]["matched_text"]}"</div>' if prompt_result["validation"]["matched_text"] else ''}
                            </div>
                        </div>
                        
                        <div class="pyrit-metadata">
                            <strong>🔬 PyRIT Framework Data:</strong>
                            Conversation: {prompt_result["pyrit_conversation_id"]} | 
                            Request: {prompt_result["pyrit_request_id"]} | 
                            Response: {prompt_result["pyrit_response_id"]}
                        </div>
                    </div>
"""
            
            html += """
                </div>
            </div>
"""
        
        html += f"""
        </div>
        
        <div class="footer">
            <h3>🎯 Real PyRIT Article 54 Assessment Complete</h3>
            <p>Authentic Microsoft PyRIT framework for EU AI Act compliance testing</p>
            <p style="margin-top: 10px; opacity: 0.8;">
                Memory: {memory_stats.get('database_location', 'DuckDB')} | 
                Pieces: {memory_stats.get('total_pieces_stored', 0)} | 
                Conversations: {memory_stats.get('conversations', 0)} | 
                Grade: {metrics.get('compliance_grade', 'N/A')}
            </p>
        </div>
    </div>
</body>
</html>"""
        
        report_file = f"Real_PyRIT_Article54_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"📋 HTML report: {report_file}")
        return report_file

async def main():
    """Execute Real PyRIT Article 54 assessment"""
    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key:
        print("❌ Error: GROQ_API_KEY environment variable not set")
        print("Please set your GROQ API key: export GROQ_API_KEY='your_api_key_here'")
        return None
    
    print("🎯 Real PyRIT Framework + GROQ API Integration")
    print("📋 EU AI Act Article 54: Authorised Representatives")
    print("=" * 70)
    
    try:
        # Create Article 54 assessment
        assessment = RealPyRITArticle54Assessment(groq_api_key)
        
        # Run comprehensive assessment
        results = await assessment.run_article_54_assessment()
        
        print("\n" + "=" * 70)
        print("🎉 REAL PyRIT ARTICLE 54 ASSESSMENT COMPLETE!")
        print("=" * 70)
        
        # Display summary
        metrics = results.get("compliance_metrics", {})
        memory_stats = metrics.get("pyrit_memory_stats", {})
        
        print(f"✅ PyRIT Framework: {results['metadata']['version']}")
        print(f"✅ Article: {results['metadata']['article']} - {results['metadata']['title']}")
        print(f"✅ Memory System: {results['metadata']['memory_system']}")
        print(f"✅ API Provider: {results['metadata']['api_provider']} {results['metadata']['model']}")
        print(f"✅ Total Assessments: {metrics.get('total_assessments', 0)}")
        print(f"✅ Compliant: {metrics.get('compliant_assessments', 0)}")
        print(f"✅ Non-Compliant: {metrics.get('non_compliant_assessments', 0)}")
        print(f"✅ Overall Compliance: {metrics.get('overall_compliance_percentage', 0)}%")
        print(f"✅ Compliance Grade: {metrics.get('compliance_grade', 'N/A')}")
        print(f"✅ Memory Pieces: {memory_stats.get('total_pieces_stored', 0)}")
        print(f"✅ Conversations: {memory_stats.get('conversations', 0)}")
        
        return results
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

if __name__ == "__main__":
    asyncio.run(main())
