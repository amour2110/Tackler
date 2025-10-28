#!/bin/bash

# Task Tackler v2.0 - Application Launcher for Unix/Linux/Mac

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Print banner
print_banner() {
    echo -e "${PURPLE}"
    echo "    ╔══════════════════════════════════════════════════════════════╗"
    echo "    ║                    🎯 Task Tackler v2.0                      ║"
    echo "    ║                Bright days, focused nights ✨                ║"
    echo "    ╚══════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
}

# Check if Python is installed
check_python() {
    if ! command -v python3 &> /dev/null; then
        echo -e "${RED}❌ Python 3 is not installed. Please install Python 3 first.${NC}"
        exit 1
    fi
}

# Check dependencies
check_dependencies() {
    echo -e "${YELLOW}🔍 Checking dependencies...${NC}"
    if ! python3 -c "import streamlit, fastapi, pandas, plotly" 2>/dev/null; then
        echo -e "${RED}❌ Missing dependencies. Installing...${NC}"
        pip3 install -r requirements.txt
    else
        echo -e "${GREEN}✅ Dependencies are installed.${NC}"
    fi
}

# Run PWA
run_pwa() {
    echo -e "${BLUE}🌐 Starting Task Tackler PWA...${NC}"
    echo -e "${CYAN}📱 Opening in your default browser...${NC}"
    
    if command -v xdg-open &> /dev/null; then
        xdg-open index.html
    elif command -v open &> /dev/null; then
        open index.html
    else
        echo -e "${YELLOW}Please open index.html in your browser manually.${NC}"
    fi
    
    echo -e "${GREEN}✅ PWA opened in browser!${NC}"
    echo -e "${CYAN}💡 Tip: You can install this as a PWA from your browser menu${NC}"
}

# Run Streamlit
run_streamlit() {
    echo -e "${BLUE}🚀 Starting Streamlit application...${NC}"
    echo -e "${CYAN}📊 Opening at http://localhost:8501${NC}"
    python3 -m streamlit run streamlit_app.py
}

# Run Backend
run_backend() {
    echo -e "${BLUE}🔧 Starting FastAPI backend...${NC}"
    echo -e "${CYAN}📡 API will be available at http://localhost:8000${NC}"
    echo -e "${CYAN}📚 API docs at http://localhost:8000/docs${NC}"
    python3 backend.py
}

# Run All
run_all() {
    echo -e "${BLUE}🚀 Starting both Streamlit and Backend...${NC}"
    echo -e "${CYAN}📊 Streamlit: http://localhost:8501${NC}"
    echo -e "${CYAN}📡 Backend API: http://localhost:8000${NC}"
    
    # Start backend in background
    python3 backend.py &
    BACKEND_PID=$!
    
    # Wait a moment for backend to start
    sleep 3
    
    # Start Streamlit
    python3 -m streamlit run streamlit_app.py
    
    # Clean up background process
    kill $BACKEND_PID 2>/dev/null
}

# Show menu
show_menu() {
    echo -e "\n${CYAN}============================================================${NC}"
    echo -e "${YELLOW}Choose which version to run:${NC}"
    echo -e "${CYAN}============================================================${NC}"
    echo -e "${GREEN}1.${NC} 🌐 Progressive Web App (PWA) - Browser-based"
    echo -e "${GREEN}2.${NC} 📊 Streamlit App - Interactive Python web app"
    echo -e "${GREEN}3.${NC} 🔧 Backend API - FastAPI REST API"
    echo -e "${GREEN}4.${NC} 🚀 Run All - Streamlit + Backend together"
    echo -e "${GREEN}5.${NC} ❌ Exit"
    echo -e "${CYAN}============================================================${NC}"
}

# Main function
main() {
    print_banner
    check_python
    check_dependencies
    
    while true; do
        show_menu
        echo -ne "${YELLOW}Enter your choice (1-5): ${NC}"
        read choice
        
        case $choice in
            1)
                run_pwa
                break
                ;;
            2)
                run_streamlit
                break
                ;;
            3)
                run_backend
                break
                ;;
            4)
                run_all
                break
                ;;
            5)
                echo -e "${GREEN}👋 Goodbye!${NC}"
                exit 0
                ;;
            *)
                echo -e "${RED}❌ Invalid choice. Please enter 1-5.${NC}"
                ;;
        esac
    done
}

# Run main function
main
