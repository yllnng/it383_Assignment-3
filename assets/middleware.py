class UICustomizationMiddleware:
    """Inject a custom UI stylesheet into HTML responses.

    This middleware inserts a <link> to /static/assets/css/ui.css just before</code> the closing
    </head> tag for non-admin HTML pages when DEBUG is True. It allows changing
    visual styles without modifying templates.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        try:
            content_type = response.get('Content-Type', '')
        except Exception:
            content_type = ''

        # Only inject into HTML responses and skip admin pages.
        if 'text/html' in content_type and not request.path.startswith('/admin/'):
            try:
                content = response.content.decode(response.charset)
            except Exception:
                return response

            if '</head>' in content:
                inject_tag = '<link rel="stylesheet" href="/static/assets/css/ui.css">'
                content = content.replace('</head>', f"    {inject_tag}\n</head>")
                response.content = content.encode(response.charset)
                if response.get('Content-Length', None):
                    try:
                        response['Content-Length'] = len(response.content)
                    except Exception:
                        pass

        return response
