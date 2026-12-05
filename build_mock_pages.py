def create_store_html_files():
    alpha_html = """<!DOCTYPE html>
<html lang="en">
<head><title>Alpha Tech Store</title></head>
<body>
    <h1>Alpha Tech Catalog</h1>
    <div class="product-card" data-sku="LAP-101">
        <h2 class="title">ThinkPad X1 Carbon</h2>
        <span class="price">$1,250.00</span>
        <span class="availability">In Stock</span>
    </div>
    <div class="product-card" data-sku="MON-202">
        <h2 class="title">Dell UltraSharp 27</h2>
        <span class="price">$420.50</span>
        <span class="availability">In Stock</span>
    </div>
    <div class="product-card" data-sku="KEY-303">
        <h2 class="title">Keychron K2 Mechanical</h2>
        <span class="price">$89.00</span>
        <span class="availability">Out of Stock</span>
    </div>
</body>
</html>"""

    beta_html = """<!DOCTYPE html>
<html lang="en">
<head><title>Beta Electronics</title></head>
<body>
    <h1>Beta Hardware Deals</h1>
    <div class="product-card" data-sku="LAP-101">
        <h2 class="title">ThinkPad X1 Carbon</h2>
        <span class="price">$1,195.00</span>
        <span class="availability">In Stock</span>
    </div>
    <div class="product-card" data-sku="MON-202">
        <h2 class="title">Dell UltraSharp 27</h2>
        <span class="price">$445.00</span>
        <span class="availability">In Stock</span>
    </div>
    <div class="product-card" data-sku="KEY-303">
        <h2 class="title">Keychron K2 Mechanical</h2>
        <span class="price">$85.50</span>
        <span class="availability">In Stock</span>
    </div>
</body>
</html>"""

    with open("store_alpha.html", "w", encoding="utf-8") as f:
        f.write(alpha_html)

    with open("store_beta.html", "w", encoding="utf-8") as f:
        f.write(beta_html)

    print("Competitor HTML files ('store_alpha.html' and 'store_beta.html') generated.")

if __name__ == "__main__":
    create_store_html_files()