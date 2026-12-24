"""Exercise only the guest cart through Nginx inside the smoke network."""
import json
from urllib.parse import quote
from urllib.request import Request, urlopen
from uuid import uuid4


def request(path, session, payload=None):
    headers = {"X-Session-Key": session, "Content-Type": "application/json"}
    data = json.dumps(payload).encode() if payload is not None else None
    with urlopen(Request("http://gateway/api/v1/" + path, data, headers), timeout=15) as response:
        return json.load(response)


def probe(call=request):
    session = str(uuid4())
    products = call("catalog/products/", session)["results"]
    for product in products:
        slug = quote(product["slug"], safe="")
        detail = call(f"catalog/products/{slug}/", session)
        variant = next((v for v in detail["variants"] if v["is_active"] and int(v["stock"]) > 0), None)
        if variant:
            break
    else:
        raise RuntimeError("No available variant on the first catalog page")

    if call("cart/", session)["items"]:
        raise RuntimeError("Fresh session already has cart items")
    call("cart/items/", session, {
        "variant_id": variant["id"], "quantity": 1, "unit_price": variant["price"],
        "product_title": detail["title"], "sku": variant["sku"],
        "size": variant.get("size") or "", "color": variant.get("color") or "",
    })
    cart = call("cart/", session)
    lines = [(item["variant_id"], item["quantity"]) for item in cart["items"]]
    if cart["user_id"] is not None or cart["session_key"] != session or lines != [(variant["id"], 1)]:
        raise RuntimeError("Guest cart did not persist the selected variant")
    if call("cart/", str(uuid4()))["items"]:
        raise RuntimeError("Cart contents crossed guest sessions")
    print("Catalog, guest add, read-back and session isolation passed")


if __name__ == "__main__":
    probe()
