#!/bin/bash

# Health Check - System Validation
# Source: dev-refactor/scripts/health_check.sh
# Confidence: 86%
# Extracted: 2025-10-16

# Validation Integration - Auto-added
VALIDATION_ENABLED=true
source "$(dirname "${BASH_SOURCE[0]}")/validation_wrapper.sh" 2>/dev/null || true


# Knowledge base learning integration
KB_WRAPPER="$(dirname "${BASH_SOURCE[0]}")/kb_wrapper.sh"
learn_from_execution() {
    if [ -f "$KB_WRAPPER" ]; then
        "$KB_WRAPPER" execute "$*" 2>/dev/null || true
    fi
}

source "$(dirname "$0")/common/logging.sh" 2>/dev/null || {
    # Fallback logging if common/logging.sh not available
    log_info() { echo "[INFO] $*"; }
    log_warn() { echo "[WARN] $*"; }
    log_error() { echo "[ERROR] $*"; }
}

check_dependencies() {
    local missing=()
    for cmd in jq git python3; do
        command -v "$cmd" >/dev/null || missing+=("$cmd")
    done
    
    if [ ${#missing[@]} -gt 0 ]; then
        log_error "Missing dependencies: ${missing[*]}"
        return 1
    fi
    log_info "All dependencies available"
}

check_disk_space() {
    local usage=$(df . | awk 'NR==2 {print $5}' | sed 's/%//')
    if [ "$usage" -gt 90 ]; then
        log_warn "Disk usage high: ${usage}%"
    else
        log_info "Disk usage OK: ${usage}%"
    fi
}

check_dependencies && check_disk_space
