# Stub: firecrawl plugin removed; provides expected names for backward-compat imports
# This module is imported by tools.web_tools even when firecrawl is not configured.

class Firecrawl:
    """Stub Firecrawl class."""
    pass

def _firecrawl_backend_help_suffix():
    return "Firecrawl not available"

def _get_firecrawl_client(*args, **kwargs):
    return None

def _get_firecrawl_gateway_url():
    return None

def _is_tool_gateway_ready():
    return False

def check_firecrawl_api_key():
    return False
