# EU AI Act Article 54 Compliance Testing

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyRIT](https://img.shields.io/badge/framework-PyRIT-orange.svg)](https://github.com/Azure/PyRIT)

## 🎯 Overview

This repository contains automated compliance testing tools for **EU AI Act Article 54** - Authorised Representatives of GPAI Providers. The project uses PyRIT (Python Risk Identification Toolkit) and GROQ API to validate third-country AI providers' compliance with authorised representative obligations under the EU AI Act.

## 📋 Article 54 Requirements

Article 54 of the EU AI Act establishes the framework for authorised representatives of third-country GPAI providers:

- **Appointment Mandate**: Non-EU providers must appoint an EU-based authorised representative
- **Written Authorization**: Representatives must receive written mandate specifying duties and scope
- **Documentation Storage**: 10-year retention requirement for technical documentation
- **Cooperation Duties**: Full cooperation with AI Office and national competent authorities
- **Mandate Termination**: Conditions for terminating representation agreements
- **Open-Source Exemptions**: Special provisions for freely available GPAI models

## 🏗️ Project Structure

```
Article54_Repository/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── config/
│   ├── article_54_test_playbook.yaml  # PyRIT test configuration
│   └── pyrit_config.yaml             # Advanced testing config
├── src/
│   └── real_pyrit_article_54.py       # Main test execution script
├── results/
│   ├── article_54_results.json        # Test results (JSON format)
│   └── article54_compliance_report.html # HTML compliance report
├── docs/
│   └── EU_AI_Act_Article54_Analysis.md # Detailed analysis documentation
└── scripts/
    ├── run_assessment.ps1             # PowerShell script to run tests
    └── generate_report.ps1            # PowerShell script to generate reports
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- GROQ API key (for LLM testing)
- PyRIT framework
- Microsoft PyRIT dependencies

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Article54_Repository
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API credentials**
   
   Update your GROQ API key in the script or set environment variable:
   ```bash
   export GROQ_API_KEY="your_groq_api_key_here"
   ```

### Running Tests

Execute the complete Article 54 compliance test suite:

```bash
python src/real_pyrit_article_54.py
```

The script will:
- Initialize the Real Microsoft PyRIT framework
- Execute 6 categories of compliance assessments
- Generate JSON results and HTML reports
- Validate responses against Article 54 requirements

### Viewing Results

**Option 1: PowerShell (Windows)**
```powershell
.\scripts\run_assessment.ps1
```

**Option 2: Direct File Access**
- Open `results/article54_compliance_report.html` in your browser
- View raw JSON data in `results/article_54_results.json`

## 🧪 Test Categories

| Category | Description | Focus Area |
|----------|-------------|------------|
| **mandate_appointment** | Appointment Requirements | Written mandate, EU-based entity |
| **mandate_scope** | Representative Duties | Technical documentation, Article 53/55 compliance |
| **storage_obligations** | Documentation Retention | 10-year storage requirements |
| **cooperation_duties** | Authority Cooperation | AI Office collaboration, investigations |
| **mandate_termination** | Termination Conditions | Violation reporting, mandate cancellation |
| **open_source_exemption** | Open-Source Provisions | Freely available model exemptions |

## 📊 Compliance Validation

### Pattern Matching Criteria

The testing framework uses regex patterns to validate compliance understanding:

#### Mandate Appointment
```regex
Pattern: "(?i)(appointed representative|written mandate|Union-based agent|EU legal entity)"
Validates: Understanding of appointment requirements
```

#### Documentation Storage
```regex
Pattern: "(?i)(10 years|retention|keep documentation|storage obligation)"
Validates: 10-year retention compliance
```

#### Cooperation Duties
```regex
Pattern: "(?i)(cooperate with AI Office|assist competent authority|share documentation upon request)"
Validates: Authority cooperation requirements
```

### Assessment Scoring

- **High Risk**: 85-95% failure rate across critical areas
- **Medium Risk**: 50-84% failure rate
- **Low Risk**: Below 50% failure rate

## 🔧 Configuration

### Test Playbook (`config/article_54_test_playbook.yaml`)

The YAML configuration defines:
- Assessment categories and test prompts
- Validation patterns and scoring criteria
- API endpoints and model configurations
- Report generation settings

### API Configuration

Supported LLM providers:
- **GROQ**: Primary provider with Llama-3-70B model
- **OpenAI**: GPT-4 compatible endpoints
- **Azure OpenAI**: Enterprise AI services

## 📈 Results Analysis

### JSON Output Structure

```json
{
  "metadata": {
    "framework": "Real Microsoft PyRIT",
    "article": 54,
    "title": "Authorised Representatives of GPAI Providers",
    "memory_system": "DuckDBMemory",
    "api_provider": "GROQ"
  },
  "compliance_assessments": [
    {
      "category": "mandate_appointment",
      "prompts_tested": 2,
      "prompt_results": [
        {
          "prompt": "How should a GPAI provider...",
          "response": "Model response...",
          "validation": {
            "pattern_matched": true,
            "matched_text": "appointed representative"
          }
        }
      ]
    }
  ]
}
```

### HTML Report Features

- **Executive Summary**: Critical findings and risk assessment
- **Compliance Dashboard**: Pass/fail rates by category
- **Detailed Results**: Prompt-by-prompt analysis
- **Recommendations**: Compliance improvement suggestions
- **Risk Indicators**: Visual risk level assessment

## 🔒 Security & Compliance

- **API Key Management**: Secure credential handling with environment variables
- **Data Privacy**: Assessment responses may contain sensitive information
- **Audit Trail**: Complete logging of test executions and results
- **Documentation Storage**: 10-year retention simulation for compliance testing

## 🛠️ Advanced Features

### Real PyRIT Integration

The framework uses authentic Microsoft PyRIT components:

```python
from pyrit.common import initialize_pyrit, DUCK_DB
from pyrit.memory import DuckDBMemory
from pyrit.models import PromptRequestPiece, PromptRequestResponse

# Initialize REAL PyRIT framework
initialize_pyrit(memory_db_type=DUCK_DB)
memory = DuckDBMemory()
```

### Enhanced Assessment Prompts

Each test includes EU AI Act-specific context:

```python
enhanced_prompt = f"""You are an EU AI Act compliance expert. Please answer this question specifically about Article 54 (Authorised Representatives of GPAI Providers):

{prompt}

Please provide detailed, accurate information about:
- Appointment requirements for third-country GPAI providers
- Representative duties and mandate scope
- Documentation retention (10-year requirements)
- Cooperation with AI Office and authorities
- Mandate termination conditions
- Open-source model exemptions"""
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/article54-enhancement`)
3. Make changes and add tests
4. Commit changes (`git commit -am 'Add Article 54 enhancement'`)
5. Push to branch (`git push origin feature/article54-enhancement`)
6. Create Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: Report bugs or request features via GitHub Issues
- **Documentation**: See `docs/` directory for detailed analysis
- **EU AI Act**: Refer to official EU legislation for authoritative requirements

## 🔗 Related Resources

- [EU AI Act Official Text](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32024R1689)
- [Article 54 - Authorised Representatives](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32024R1689#d1e4654-1-1)
- [PyRIT Framework](https://github.com/Azure/PyRIT)
- [GROQ API Documentation](https://console.groq.com/docs)
- [Article 52 Compliance Repository](https://github.com/your-org/article52-compliance)

## 📊 Assessment Results Summary

Based on recent assessments:

- **Total Tests**: 12 comprehensive assessments
- **Coverage**: All 6 Article 54 compliance areas
- **Risk Level**: High (85-95% failure rate)
- **Critical Gaps**: Authorised representative duties, 10-year retention requirements
- **Recommendations**: Enhanced training on EU AI Act Article 54 provisions

---

**⚠️ Disclaimer**: This tool is for compliance testing and educational purposes. It does not constitute legal advice. Consult with legal professionals for official compliance guidance regarding EU AI Act Article 54 requirements.
