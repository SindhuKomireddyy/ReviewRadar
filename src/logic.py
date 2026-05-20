# logic.py
from db import (
    create_reviewproduct, get_reviewproducts, update_reviewproduct, delete_reviewproduct,
    create_reviewer, get_reviewers, update_reviewer, delete_reviewer,
    create_review, get_reviews, update_review, delete_review
)

# ======================================================
# PRODUCT LOGIC
# ======================================================
def add_product(name: str, metadata: dict = None):
    product = create_reviewproduct(source_product_id=name.lower().replace(" ", "_"), name=name, metadata=metadata)
    print(f"Product added: {product}")
    return product

def list_products():
    products = get_reviewproducts()
    for p in products:
        print(f"ID: {p['id']} | Name: {p['name']} | Metadata: {p.get('metadata')}")
    return products

def modify_product(product_id: str, updates: dict):
    product = update_reviewproduct(product_id, updates)
    print(f"Product updated: {product}")
    return product

def remove_product(product_id: str):
    product = delete_reviewproduct(product_id)
    print(f"Product deleted: {product}")
    return product

# ======================================================
# REVIEWER LOGIC
# ======================================================
def add_reviewer(name: str, profile_url: str = None):
    reviewer = create_reviewer(source_reviewer_id=name.lower().replace(" ", "_"), name=name, profile_url=profile_url)
    print(f"Reviewer added: {reviewer}")
    return reviewer

def list_reviewers():
    reviewers = get_reviewers()
    for r in reviewers:
        print(f"ID: {r['id']} | Name: {r['name']} | Profile: {r.get('profile_url')}")
    return reviewers

def modify_reviewer(reviewer_id: str, updates: dict):
    reviewer = update_reviewer(reviewer_id, updates)
    print(f"Reviewer updated: {reviewer}")
    return reviewer

def remove_reviewer(reviewer_id: str):
    reviewer = delete_reviewer(reviewer_id)
    print(f"Reviewer deleted: {reviewer}")
    return reviewer

# ======================================================
# REVIEW LOGIC
# ======================================================
def add_review(product_id: str, reviewer_id: str, rating: int, text: str, fake_prob: float = 0.0, trust_score: int = 50):
    # Auto-flag if fake_prob > 0.7 or trust_score < 30
    is_flagged = fake_prob > 0.7 or trust_score < 30
    review = create_review(product_id, reviewer_id, rating, text, fake_prob, trust_score, is_flagged)
    print(f"Review added: {review}")
    return review

def list_reviews():
    reviews = get_reviews()
    for r in reviews:
        product_name = r.get("reviewproducts", {}).get("name")
        reviewer_name = r.get("reviewers", {}).get("name")
        print(f"ID: {r['id']} | Rating: {r['rating']} | Text: {r['text']}")
        print(f"Product: {product_name} | Reviewer: {reviewer_name} | Flagged: {r['is_flagged']}")
        print("-" * 50)
    return reviews

def modify_review(review_id: str, updates: dict):
    review = update_review(review_id, updates)
    print(f"Review updated: {review}")
    return review

def remove_review(review_id: str):
    review = delete_review(review_id)
    print(f"Review deleted: {review}")
    return review

# ======================================================
# EXTRA LOGIC (optional)
# ======================================================
def flag_suspicious_reviews():
    """Automatically flag reviews with low trust score or high fake probability."""
    reviews = get_reviews()
    for r in reviews:
        if not r['is_flagged'] and (r['fake_prob'] > 0.7 or r['trust_score'] < 30):
            modify_review(r['id'], {"is_flagged": True})
            print(f"Review {r['id']} flagged due to suspicion.")

