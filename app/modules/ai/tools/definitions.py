BUSINESS_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_products",
            "description": (
                "List the products belonging to the "
                "current merchant business. Use this "
                "for questions about what products "
                "the business sells."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_product",
            "description": (
                "Get detailed information about one "
                "product in the current business, "
                "including variants and inventory."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": (
                            "Product name, partial name, "
                            "SKU, color, size, or other "
                            "product-identifying text."
                        ),
                    }
                },
                "required": [
                    "query",
                ],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_inventory",
            "description": (
                "Get current variant-level inventory "
                "for a product in the current business."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": (
                            "Product, SKU, color, size "
                            "or variant description."
                        ),
                    }
                },
                "required": [
                    "query",
                ],
            },
        },
    },
]
