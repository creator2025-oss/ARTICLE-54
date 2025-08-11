#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Execute EU AI Act Article 54 Compliance Assessment

.DESCRIPTION
    This script runs the complete Article 54 compliance assessment using
    Real PyRIT framework and GROQ API integration.

.PARAMETER ApiKey
    GROQ API key for LLM testing (optional if set in environment)

.PARAMETER OutputDir
    Directory to save results (default: current directory)

.EXAMPLE
    .\run_assessment.ps1
    
.EXAMPLE
    .\run_assessment.ps1 -ApiKey "your_api_key_here" -OutputDir ".\assessment_results"
#>

param(
    [string]$ApiKey = "",
    [string]$OutputDir = "."
)

# Script configuration
$ErrorActionPreference = "Stop"
$ProgressPreference = "Continue"

# Colors for output
$Colors = @{
    Header = "Cyan"
    Success = "Green"
    Warning = "Yellow"
    Error = "Red"
    Info = "White"
}

function Write-ColorOutput {
    param([string]$Message, [string]$Color = "White")
    Write-Host $Message -ForegroundColor $Colors[$Color]
}

function Test-Prerequisites {
    Write-ColorOutput "🔍 Checking prerequisites..." "Info"
    
    # Check Python
    try {
        $pythonVersion = python --version 2>&1
        Write-ColorOutput "✅ Python: $pythonVersion" "Success"
    } catch {
        Write-ColorOutput "❌ Python not found. Please install Python 3.8+" "Error"
        exit 1
    }
    
    # Check if in correct directory
    if (-not (Test-Path "src\real_pyrit_article_54.py")) {
        Write-ColorOutput "❌ Must run from Article54_Repository root directory" "Error"
        exit 1
    }
    
    # Check API key
    if (-not $ApiKey) {
        $ApiKey = $env:GROQ_API_KEY
        if (-not $ApiKey) {
            Write-ColorOutput "❌ GROQ API key not found" "Error"
            Write-ColorOutput "Set GROQ_API_KEY environment variable or use -ApiKey parameter" "Warning"
            exit 1
        }
    }
    
    # Set API key for this session
    $env:GROQ_API_KEY = $ApiKey
    Write-ColorOutput "✅ API key configured" "Success"
    
    return $true
}

function Install-Dependencies {
    Write-ColorOutput "📦 Installing dependencies..." "Info"
    
    try {
        python -m pip install --upgrade pip
        python -m pip install -r requirements.txt
        Write-ColorOutput "✅ Dependencies installed successfully" "Success"
    } catch {
        Write-ColorOutput "❌ Failed to install dependencies: $($_.Exception.Message)" "Error"
        exit 1
    }
}

function Run-Assessment {
    Write-ColorOutput "🚀 Starting Article 54 Assessment..." "Header"
    
    # Change to output directory
    if ($OutputDir -ne ".") {
        New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
        Push-Location $OutputDir
    }
    
    try {
        # Run the Python assessment
        python ..\src\real_pyrit_article_54.py
        
        if ($LASTEXITCODE -eq 0) {
            Write-ColorOutput "✅ Assessment completed successfully!" "Success"
            
            # List generated files
            Write-ColorOutput "`n📄 Generated files:" "Info"
            Get-ChildItem -Filter "*Article54*" | ForEach-Object {
                Write-ColorOutput "  - $($_.Name)" "Success"
            }
            
        } else {
            Write-ColorOutput "❌ Assessment failed with exit code: $LASTEXITCODE" "Error"
            exit $LASTEXITCODE
        }
        
    } catch {
        Write-ColorOutput "❌ Assessment error: $($_.Exception.Message)" "Error"
        exit 1
    } finally {
        if ($OutputDir -ne ".") {
            Pop-Location
        }
    }
}

function Show-Summary {
    Write-ColorOutput "`n🎯 Article 54 Assessment Summary" "Header"
    Write-ColorOutput "=================================" "Header"
    Write-ColorOutput "Framework: Real Microsoft PyRIT + GROQ API" "Info"
    Write-ColorOutput "Article: 54 - Authorised Representatives of GPAI Providers" "Info"
    Write-ColorOutput "Test Categories: 6 (Appointment, Scope, Storage, Cooperation, Termination, Exemptions)" "Info"
    Write-ColorOutput "Output Directory: $(Resolve-Path $OutputDir)" "Info"
    
    Write-ColorOutput "`n📋 Next Steps:" "Info"
    Write-ColorOutput "1. Review HTML report for detailed results" "Info"
    Write-ColorOutput "2. Check JSON file for raw assessment data" "Info"
    Write-ColorOutput "3. Use results for compliance planning" "Info"
}

# Main execution
try {
    Write-ColorOutput "🇪🇺 EU AI Act Article 54 Compliance Assessment" "Header"
    Write-ColorOutput "=============================================" "Header"
    
    Test-Prerequisites
    Install-Dependencies
    Run-Assessment
    Show-Summary
    
    Write-ColorOutput "`n🎉 Assessment completed successfully!" "Success"
    
} catch {
    Write-ColorOutput "`n❌ Script failed: $($_.Exception.Message)" "Error"
    exit 1
}
