import requests

get_product_info_tool = {
    "name": "getProductInfo",
    "description": "Fetch product information from the website database. Return JSON only. \
If the user did not provide a productName, ask the user to provide it before calling this tool.",
    "parameters": {
        "type": "object",
        "properties": {
            "productName": {
                "type": "string",
                "description": "The name of the product the user wants information about",
            },
        },
        "required": ["productName"],
        "additionalProperties": False,
    },
}


def getProductInfo(productName):
    URL_PRODUCTS = "http://localhost:3000/products"
    page = 1
    limit = 20
    url = f"{URL_PRODUCTS}/search?search={productName}&delivered=false&limit=1000"
    response = requests.get(url)
    print(response.status_code)
    # print(response.text)  # מה שהשרת באמת מחזיר
    return response.json()
