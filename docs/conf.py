import os
import sys

sys.path.insert(0, os.path.abspath('.'))

# Project info
project = 'Smart Connect HP'
author = 'Edna Reindel'
release = '1.0'

# General config
extensions = []

templates_path = ['_templates']
exclude_patterns = []

# HTML settings
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

# ✅ Bing Verification (WORKING METHOD)
html_context = {
    "<meta name="msvalidate.01" content="214C7D8E0F7332F4B60D0DB6AD29FA86" />'
}
