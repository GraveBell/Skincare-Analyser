import heapq


from DataStruc1 import (
    stack_create, stack_push, stack_items,
    queue_create, queue_enqueue, queue_dequeue, queue_is_empty,
    bst_create, bst_insert, bst_search,
    avl_insert, avl_inorder    # make sure these exist in DataStruc1
)
from Products1 import products

#conflict graph
ingredient_graph = {
    "retinol": ["vitamin c", "salicylic acid"],
    "vitamin c": ["retinol"],
    "salicylic acid": ["retinol"],
    "fragrance": ["sensitive skin"],
    "alcohol": ["sensitive skin"]
}

def check_graph_conflicts(ingredients):
    """Return a list of warning strings based on ingredient_graph."""
    warnings = []
    for ing in ingredients:
        ing = ing.lower()
        if ing in ingredient_graph:
            for conflict in ingredient_graph[ing]:
                warnings.append(
                    f"⚠ {ing.title()} should not be used with {conflict.title()}"
                )
    return warnings


_history = stack_create()
_recommendations = queue_create()
_product_tree = bst_create()

# put products into bst
def load_products_to_tree():
    global _product_tree
    _product_tree = bst_create()
    for name, details in products.items():
        _product_tree = bst_insert(_product_tree, name, details)

load_products_to_tree()

def compute_score(details, skin_type, concern, budget, fragrance_pref):
    score = 0

    if skin_type in [s.lower() for s in details.get("skin_types", [])]:
        score += 3

    if concern in [c.lower() for c in details.get("concerns", [])]:
        score += 3

    if budget == details.get("price", "").lower():
        score += 1

    frag = details.get("fragrance", "").lower()
    if fragrance_pref == "no" and frag in ["none", "low"]:
        score += 1
    elif fragrance_pref == "yes" and frag in ["low", "high"]:
        score += 1

    return score


# main analyzing func
def analyze_skin(skin_type, concern=None, budget=None, fragrance_pref=None):
    global _recommendations
    
    _recommendations = queue_create()

    skin_type = (skin_type or "").strip().lower()
    concern = (concern or "").strip().lower()
    budget = (budget or "").strip().lower()
    fragrance_pref = (fragrance_pref or "").strip().lower()

   
    stack_push(_history, {
        "skin_type": skin_type,
        "concern": concern,
        "budget": budget,
        "fragrance_pref": fragrance_pref
    })

    # filter & enqueue matching products
    for name, details in products.items():
        if isinstance(details, dict):
            match = True
            
            skin_types = [s.lower() for s in details.get("skin_types", [])]
            if skin_type and skin_type not in skin_types and "all" not in skin_types:
                match = False

            if concern:
                concerns = [c.lower() for c in details.get("concerns", [])]
                if concern not in concerns and "none" not in concerns:
                    match = False

            if budget and budget != details.get("price", "").lower():
                match = False

            
            if fragrance_pref:
                frag = details.get("fragrance", "").lower()
                if fragrance_pref == "no" and frag not in ["none", "low"]:
                    match = False
                elif fragrance_pref == "yes" and frag == "none":
                    match = False

            if match:
                queue_enqueue(_recommendations, name)


def enqueue_extra(product_name):
    queue_enqueue(_recommendations, product_name)

def get_recommendations():
    out = []
    avl_root = None
    heap = []   # max heap 

    # PROCESS QUEUE → AVL + HEAP
    while not queue_is_empty(_recommendations):
        name = queue_dequeue(_recommendations)
        details = bst_search(_product_tree, name)

        if not isinstance(details, dict):
            continue

        # avl inserting sorting by price
        price_str = details.get("price", "mid").lower()
        price_value = {"low": 1, "mid": 2, "premium": 3}.get(price_str, 2)
        avl_root = avl_insert(avl_root, price_value, name)

        # heap inserting ranking by its score and stuf
        score = compute_score(details, 
                              details["skin_types"][0].lower(), 
                              details["concerns"][0].lower(), 
                              details["price"].lower(), 
                              details["fragrance"].lower())
        heapq.heappush(heap, (-score, name))  # negative fr maaxheap

    # gettin top 3 frmheap
    top3 = []
    for _ in range(min(3, len(heap))):
        score, name = heapq.heappop(heap)
        top3.append(name)

    for name in top3:
        details = products[name]
        text = f"{name.replace('_',' ').title()}: {details['description']}"

        # checking confkicts
        conflicts = check_graph_conflicts(details.get("ingredients", []))
        if conflicts:
            text += "\n" + "\n".join(conflicts)

        out.append(text)

    return out



def get_history():
    return stack_items(_history)
